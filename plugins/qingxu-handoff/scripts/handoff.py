"""Local handoff storage; no Codex history, provider, GUI or usage imports."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import uuid

from sync import publish_new, read_file, safe_path

MAX_SUMMARY = 16 * 1024
MAX_FILE = 48 * 1024
HEADER = "<!-- qingxu-plugin:v1 "


def project_identity(project):
    path = safe_path(Path(project))
    if not path.is_dir():
        raise ValueError("项目必须是当前工作区中已存在的本地绝对目录")
    path = path.resolve(strict=True)
    key = hashlib.sha256(os.path.normcase(str(path)).encode("utf-8")).hexdigest()[:24]
    return path, key


def store_root(store=None):
    if store is None:
        store = (Path("E:/AI_Tools/Codex/data/qingxu-handoff") if os.name == "nt"
                 else Path.home() / ".local/share/qingxu-handoff")
    return safe_path(Path(store))


def folder_for(project, store=None):
    path, key = project_identity(project)
    return path, key, safe_path(store_root(store) / key)


def text_label(value, name, required=True):
    if not isinstance(value, str) or len(value) > 160 or any(ord(c) < 32 for c in value):
        raise ValueError(f"{name}必须是至多160字符的单行文本")
    value = value.strip()
    if required and not value:
        raise ValueError(f"缺少{name}")
    return value


def summary_text(raw):
    text = raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").strip() + "\n"
    if not text.strip() or "\x00" in text or len(text.encode("utf-8")) > MAX_SUMMARY:
        raise ValueError("摘要须为非空UTF-8文本，不含NUL，且不超过16KiB")
    return text


def resume_prompt(project_path, file_path):
    """Copyable message with slash paths, avoiding Markdown backslash escaping."""
    project_arg = json.dumps(Path(project_path).as_posix(), ensure_ascii=False)
    file_arg = json.dumps(Path(file_path).as_posix(), ensure_ascii=False)
    return (
        "使用 $qingxu-handoff:qingxu-resume 继续原任务。\n"
        f"唯一项目/工作树执行目录（JSON字符串）：{project_arg}\n"
        f"交接文件（JSON字符串）：{file_arg}\n"
        "不得用默认 cwd、父目录、插件目录或其他目录替代工作树。先运行 read，"
        "--project 与 --file 分别取上面两个 JSON 字符串解析后的确切路径，"
        "原样按当前工具或 shell 安全传参，不把 JSON 引号当作路径字符；核对通过后再继续。"
    )


def load(project, file, store=None):
    path, key, folder = folder_for(project, store)
    target = safe_path(Path(file))
    if target.parent != folder or not re.fullmatch(r"handoff-[0-9TZ-]+-[0-9a-f]{12}\.md", target.name):
        raise ValueError("交接文件不在当前项目的轻续交接目录")
    raw = read_file(target, MAX_FILE).decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    line, sep, body = raw.partition("\n")
    if not sep or not line.startswith(HEADER) or not line.endswith(" -->"):
        raise ValueError("不是轻续插件交接文件；旧版文件不能自动冒充已绑定的插件交接")
    meta = json.loads(line[len(HEADER):-4])
    if not isinstance(meta, dict) or type(meta.get("schema")) is not int or meta["schema"] != 1:
        raise ValueError("交接格式版本无效")
    if meta.get("project_key") != key or meta.get("project_path") != str(path):
        raise ValueError("交接属于另一个项目或工作树")
    normalized = summary_text(body.encode("utf-8"))
    if normalized != body or hashlib.sha256(body.encode("utf-8")).hexdigest() != meta.get("sha256"):
        raise ValueError("摘要已变化或损坏，停止接续")
    text_label(meta.get("source_label"), "来源说明")
    if meta.get("source_thread_id") is not None:
        text_label(meta["source_thread_id"], "来源聊天ID")
    created = datetime.fromisoformat(meta["created_at"])
    if created.tzinfo is None:
        raise ValueError("交接时间缺少时区")
    age = (datetime.now(timezone.utc) - created).total_seconds()
    warnings = ["文件哈希只检查完整性，不证明模型摘要事实或聊天身份。"]
    if meta.get("source_thread_id") is None:
        warnings.append("宿主未提供来源聊天ID；来源说明由保存时的聊天生成，未认证。")
    if age > 86400:
        warnings.append("交接超过一天，先核对现场。")
    if age < -300:
        warnings.append("交接时间在未来，请核对本机时钟与来源。")
    return {"status": "READ_VERIFIED", "file": str(target),
            "resume_prompt": resume_prompt(path, target),
            "metadata": meta, "summary": body, "warnings": warnings}


def save(project, input_file, source_label, store=None, source_thread_id=None):
    path, key, folder = folder_for(project, store)
    body = summary_text(read_file(Path(input_file), MAX_SUMMARY))
    label = text_label(source_label, "来源说明")
    thread = text_label(source_thread_id, "来源聊天ID") if source_thread_id is not None else None
    now = datetime.now(timezone.utc)
    meta = {"schema": 1, "project_key": key, "project_path": str(path),
            "source_label": label, "source_thread_id": thread,
            "created_at": now.isoformat(),
            "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest()}
    payload = (HEADER + json.dumps(meta, ensure_ascii=True, separators=(",", ":")) + " -->\n" + body).encode("utf-8")
    if len(payload) > MAX_FILE:
        raise ValueError("完整交接文件超过48KiB")
    safe_path(folder).mkdir(parents=True, exist_ok=True)
    safe_path(folder)
    target = folder / f"handoff-{now:%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:12]}.md"
    publish_new(target, payload, MAX_FILE)
    result = load(path, target, store)
    result.pop("summary")
    result["status"] = "SAVED_READ_VERIFIED"
    result["continued_in_new_chat"] = False
    return result


def list_handoffs(project, store=None):
    _, _, folder = folder_for(project, store)
    if not folder.exists():
        return {"status": "LISTED", "handoffs": []}
    paths = []
    with os.scandir(folder) as entries:
        for index, entry in enumerate(entries):
            if index >= 1000:
                raise ValueError("交接目录过大，请指定保存回执中的文件路径")
            if entry.name.startswith("handoff-") and entry.name.endswith(".md"):
                paths.append(Path(entry.path))
    items = []
    for file in sorted(paths, reverse=True)[:20]:
        try:
            record = load(project, file, store)
            record.pop("summary")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            record = {"status": "INVALID", "file": str(file), "error": str(exc)}
        items.append(record)
    return {"status": "LISTED", "handoffs": items, "has_more": len(paths) > 20}


def main(argv=None):
    parser = argparse.ArgumentParser(description="轻续上下文交接：仅本地文件，无后台扫描")
    parser.add_argument("action", choices=("save", "list", "read"))
    parser.add_argument("--project", required=True, help="当前聊天的确切项目根目录，必须是绝对路径")
    parser.add_argument("--store", help="内部验收/自定义部署的绝对交接目录；正常使用无需填写")
    parser.add_argument("--input", help="由当前聊天生成的UTF-8摘要绝对路径")
    parser.add_argument("--source", help="当前任务的简短来源说明")
    parser.add_argument("--thread", help="仅在宿主实际提供时使用真实聊天ID，禁止编造")
    parser.add_argument("--file", help="保存回执中的交接文件绝对路径")
    args = parser.parse_args(argv)
    try:
        if args.action == "save":
            if not args.input or not args.source:
                parser.error("save 需要 --input 与 --source")
            result = save(args.project, args.input, args.source, args.store, args.thread)
        elif args.action == "read":
            if not args.file:
                parser.error("read 需要 --file")
            result = load(args.project, args.file, args.store)
        else:
            result = list_handoffs(args.project, args.store)
        print(json.dumps(result, ensure_ascii=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}, ensure_ascii=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
