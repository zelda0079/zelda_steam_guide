import os
import re


def md_to_steam_bbcode(text: str) -> str:
    """將 Markdown 轉換為 Steam BBCode"""

    # 1. 保護程式碼區塊
    code_blocks = []

    def save_code_block(match):
        code_blocks.append(match.group(1))
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"

    text = re.sub(r"```[a-zA-Z0-9]*\n(.*?)\n```", save_code_block, text, flags=re.DOTALL)

    # 2. 保護行內程式碼
    inline_codes = []

    def save_inline_code(match):
        inline_codes.append(match.group(1))
        return f"__INLINE_CODE_{len(inline_codes)-1}__"

    text = re.sub(r"`([^`\n]+)`", save_inline_code, text)

    # 3. 標題轉換 (Steam 僅支援 h1~h3，h4~h6 降級為粗體)
    text = re.sub(r"^#\s+(.+)$", r"[h1]\1[/h1]", text, flags=re.MULTILINE)
    text = re.sub(r"^##\s+(.+)$", r"[h2]\1[/h2]", text, flags=re.MULTILINE)
    text = re.sub(r"^###\s+(.+)$", r"[h3]\1[/h3]", text, flags=re.MULTILINE)
    text = re.sub(r"^#{4,6}\s+(.+)$", r"[b]\1[/b]", text, flags=re.MULTILINE)

    # 4. 分隔線
    text = re.sub(r"^[-*_]{3,}\s*$", r"[hr][/hr]", text, flags=re.MULTILINE)

    # 5. 文字樣式
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"[b][i]\1[/i][/b]", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"[b]\1[/b]", text)
    text = re.sub(r"__(.+?)__", r"[b]\1[/b]", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"[i]\1[/i]", text)
    text = re.sub(r"(?<!_)_(?!_)(.+?)(?<!_)_(?!_)", r"[i]\1[/i]", text)
    text = re.sub(r"~~(.+?)~~", r"[strike]\1[/strike]", text)

    # 6. 劇透標籤
    text = re.sub(r"\|\|(.+?)\|\|", r"[spoiler]\1[/spoiler]", text)

    # 7. 圖片與超連結
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r"[img]\2[/img]", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"[url=\2]\1[/url]", text)

    # 8. 引用區塊
    def replace_quotes(match):
        lines = match.group(0).strip().split("\n")
        cleaned = [re.sub(r"^>\s?", "", line) for line in lines]
        return "[quote]\n" + "\n".join(cleaned) + "\n[/quote]"

    text = re.sub(r"(?:^>.*(?:\n|$))+", replace_quotes, text, flags=re.MULTILINE)

    # 9. 無序與有序清單
    def replace_ul(match):
        lines = match.group(0).strip().split("\n")
        items = [re.sub(r"^[-*+]\s+", "[*]", line) for line in lines]
        return "[list]\n" + "\n".join(items) + "\n[/list]\n"

    text = re.sub(r"(?:^[-*+]\s+.*(?:\n|$))+", replace_ul, text, flags=re.MULTILINE)

    def replace_ol(match):
        lines = match.group(0).strip().split("\n")
        items = [re.sub(r"^\d+\.\s+", "[*]", line) for line in lines]
        return "[olist]\n" + "\n".join(items) + "\n[/olist]\n"

    text = re.sub(r"(?:^\d+\.\s+.*(?:\n|$))+", replace_ol, text, flags=re.MULTILINE)

    # 10. 還原程式碼
    for i, code in enumerate(inline_codes):
        text = text.replace(f"__INLINE_CODE_{i}__", f"[noparse]{code}[/noparse]")

    for i, block in enumerate(code_blocks):
        text = text.replace(f"__CODE_BLOCK_{i}__", f"[code]\n{block}\n[/code]")

    return text.strip()


def steam_bbcode_to_md(text: str) -> str:
    """將 Steam BBCode 轉換回 Markdown"""

    # 1. 保護 [code] 區塊
    code_blocks = []

    def save_code_block(match):
        code_blocks.append(match.group(1).strip("\n"))
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"

    text = re.sub(r"\[code\](.*?)\[/code\]", save_code_block, text, flags=re.DOTALL | re.IGNORECASE)

    # 2. 標題轉換
    text = re.sub(r"\[h1\](.*?)\[/h1\]", r"# \1", text, flags=re.IGNORECASE)
    text = re.sub(r"\[h2\](.*?)\[/h2\]", r"## \1", text, flags=re.IGNORECASE)
    text = re.sub(r"\[h3\](.*?)\[/h3\]", r"### \1", text, flags=re.IGNORECASE)

    # 3. 分隔線
    text = re.sub(r"\[hr\]\[/hr\]|\[hr\]", r"---", text, flags=re.IGNORECASE)

    # 4. 文字樣式
    text = re.sub(r"\[b\](.*?)\[/b\]", r"**\1**", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"\[i\](.*?)\[/i\]", r"*\1*", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"\[u\](.*?)\[/u\]", r"<u>\1</u>", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"\[strike\](.*?)\[/strike\]", r"~~\1~~", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"\[spoiler\](.*?)\[/spoiler\]", r"||\1||", text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"\[noparse\](.*?)\[/noparse\]", r"`\1`", text, flags=re.DOTALL | re.IGNORECASE)

    # 5. 圖片與超連結
    text = re.sub(r"\[img\](.*?)\[/img\]", r"![](\1)", text, flags=re.IGNORECASE)
    text = re.sub(r"\[url=(.*?)\](.*?)\[/url\]", r"[\2](\1)", text, flags=re.IGNORECASE)
    text = re.sub(r"\[url\](.*?)\[/url\]", r"[\1](\1)", text, flags=re.IGNORECASE)

    # 6. 引用區塊
    def replace_bb_quote(match):
        author = match.group(1)
        content = match.group(2).strip()
        lines = content.split("\n")
        quoted = "\n".join([f"> {line}" for line in lines])
        if author:
            return f"> **{author}:**\n{quoted}"
        return quoted

    text = re.sub(
        r"\[quote(?:=(.*?))?\](.*?)\[/quote\]",
        replace_bb_quote,
        text,
        flags=re.DOTALL | re.IGNORECASE,
    )

    # 7. 無序與有序清單
    def replace_bb_ul(match):
        content = match.group(1).strip()
        items = re.split(r"\[\*\]", content)
        md_items = [f"- {item.strip()}" for item in items if item.strip()]
        return "\n".join(md_items)

    text = re.sub(r"\[list\](.*?)\[/list\]", replace_bb_ul, text, flags=re.DOTALL | re.IGNORECASE)

    def replace_bb_ol(match):
        content = match.group(1).strip()
        items = re.split(r"\[\*\]", content)
        md_items = [f"{idx}. {item.strip()}" for idx, item in enumerate(items, 1) if item.strip()]
        return "\n".join(md_items)

    text = re.sub(r"\[olist\](.*?)\[/olist\]", replace_bb_ol, text, flags=re.DOTALL | re.IGNORECASE)

    # 8. 還原程式碼區塊
    for i, block in enumerate(code_blocks):
        text = text.replace(f"__CODE_BLOCK_{i}__", f"```\n{block}\n```")

    return text.strip()


def interactive_main():
    print("=" * 45)
    print("   Markdown <-> Steam BBCode 雙向轉換工具")
    print("=" * 45)

    # 1. 輸入目錄 (直接按 Enter 預設為當前目錄)
    directory = input("1. 請輸入目標目錄路徑 (直接按 Enter 使用當前目錄): ").strip()
    if not directory:
        directory = "."

    if not os.path.isdir(directory):
        print(f"❌ 找不到目錄：{directory}")
        return

    # 列出該目錄下的 .md 與 .txt 檔案供參考
    files = [f for f in os.listdir(directory) if f.endswith((".md", ".txt"))]
    if files:
        print(f"   📂 目錄內可參考的檔案：{', '.join(files)}")

    # 2. 輸入指定檔名
    filename = input("\n2. 請輸入要轉換的檔案名稱 (例如 README.md): ").strip()
    filepath = os.path.join(directory, filename)

    if not filename or not os.path.isfile(filepath):
        print(f"❌ 找不到檔案：{filepath}")
        return

    # 3. 選擇轉換方向
    print("\n3. 請選擇轉換方向：")
    print("   [1] Markdown  ->  Steam BBCode")
    print("   [2] Steam BBCode  ->  Markdown")
    mode_choice = input("   請輸入選項 (1 或 2): ").strip()

    if mode_choice not in ("1", "2"):
        print("❌ 無效的選項，程式結束。")
        return

    # 4. 選擇是否覆蓋原檔
    print("\n4. 請選擇儲存方式：")
    print("   [1] 另存新檔 (保留原檔)")
    print("   [2] 直接覆蓋原檔")
    save_choice = input("   請輸入選項 (1 或 2): ").strip()

    if save_choice not in ("1", "2"):
        print("❌ 無效的選項，程式結束。")
        return

    # 讀取與執行轉換
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    base_name, _ = os.path.splitext(filename)

    if mode_choice == "1":
        result = md_to_steam_bbcode(content)
        out_filename = filename if save_choice == "2" else f"{base_name}_steam.txt"
    else:
        result = steam_bbcode_to_md(content)
        out_filename = filename if save_choice == "2" else f"{base_name}_converted.md"

    out_filepath = os.path.join(directory, out_filename)

    with open(out_filepath, "w", encoding="utf-8") as f:
        f.write(result)

    print("\n" + "-" * 45)
    if save_choice == "2":
        print(f"✅ 轉換完成！已直接覆蓋原檔：{out_filepath}")
    else:
        print(f"✅ 轉換完成！已另存為新檔：{out_filepath}")


if __name__ == "__main__":
    interactive_main()

