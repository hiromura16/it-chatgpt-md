# Pythonの処理　package_data_skill.py

[総合目次](../../../../README.md) ｜ [データ分析](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/data-context-extractor/scripts/package_data_skill.py)

> 日本語注記・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`data/skills/data-context-extractor/scripts/package_data_skill.py`

Pythonスクリプト。説明・注記などを原文の行番号で参照できます。

- `3行`　生成されたデータ解析スキルを、.skillファイル(zip形式)にパッケージ化します。
- `19行`　「スキル構造の「基本検証」」」
- `21行`　SKILL.md がインストールされているか確認
- `24行`　返し 偽物, 「キス SKILL.md」
- `26行`　SKILL.mdはフロントマッターにチェック
- `28行`　content.startswith("---") でなければ:
- `29行`　偽物を返す「SKILL.mdがYAMLの正面マッターを欠落させる」
- `31行`　必須のフロントマッターフィールドをチェック
- `32行`　コンテンツに "name:" がない場合[:500]:
- `33行`　返り値 False, "SKILL.md 行方不明 'name' が Frontmatter"
- `34行`　もし "description:" が content[:1000] でない場合:
- `35行`　戻り値 False, "SKILL.md 行方不明の 'description' が Frontmatter"
- `37行`　満たされていないプレースホルダーのテキストをチェックしてください
- `38行`　コンテンツまたはコンテンツの「[COMPANY]」で「[PLACEHOLDER]」の場合:
- `39行`　返し 偽物, 「SKILL.md は、埋め込まれていないプレースホルダーテキストを含みます」
- `41行`　戻り値 true、 "Validation pass"
- `46行`　スキルフォルダーを .skill ファイルにパッケージ化します。
- `49行`　skill_path : スキルフォルダへのパス
- `50行`　output_dir : 出力ディレクトリのオプション
- `53行`　作成した .skill ファイルへのパス、またはエラーの場合の None
- `57行`　フォルダが有効化されている
- `59行`　print(f"Error: スキルフォルダーが見つかりません: { skill_path }")
- `63行`　print(f"Error: Path はディレクトリではなく、{ skill_path }")
- `66行`　検証を実行
- `67行`　print(「評価スキル」)
- `70行`　print(f"Validation が失敗しました: {message}")
- `74行`　出力場所を決定
- `84行`　zipファイルを作成する
- `86行`　zipfile.ZipFile(skill_filename、'w'、 zipfile.ZIP_DEFLATED) をzipfとして使用:
- `87行`　のための file_path でん skill_path.rglob ('*'):
- `89行`　隠しファイルと一般的なジャンクをスキップ
- `90行`　部品に(part.startswith('.')) が file_path.parts ):
- `92行`　場合 file_path.name '__pycache__' で、 .DS_Store ','Thumbs.db' の一覧です。
- `95行`　zip内の相対パスを計算する
- `100行`　プリント(f)\nSuccessfully パッケージスキル: { skill_filename })
- `104行`　print(f"zipファイルを作成するエラー:{e}")
- `114行`　output_dir = sys.argv[2] レン(sys.argv)の場合 > 2 それ以外の場合
- `116行`　印刷(f)包装技術:{ skill_path}
- `118行`　print(f) 出力ディレクトリ: { output_dir }
- `122行`　sys.exit(0 結果が他の場合)

---

## 原文

````text
#!/usr/bin/env python3
"""
Package a generated data analysis skill into a distributable .skill file (zip format).

Usage:
    python package_data_skill.py <path/to/skill-folder> [output-directory]

Example:
    python package_data_skill.py /home/claude/acme-data-analyst
    python package_data_skill.py /home/claude/acme-data-analyst /tmp/outputs
"""

import sys
import zipfile
from pathlib import Path


def validate_skill(skill_path: Path) -> tuple[bool, str]:
    """Basic validation of skill structure."""

    # Check SKILL.md exists
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return False, "Missing SKILL.md"

    # Check SKILL.md has frontmatter
    content = skill_md.read_text()
    if not content.startswith("---"):
        return False, "SKILL.md missing YAML frontmatter"

    # Check for required frontmatter fields
    if "name:" not in content[:500]:
        return False, "SKILL.md missing 'name' in frontmatter"
    if "description:" not in content[:1000]:
        return False, "SKILL.md missing 'description' in frontmatter"

    # Check for placeholder text that wasn't filled in
    if "[PLACEHOLDER]" in content or "[COMPANY]" in content:
        return False, "SKILL.md contains unfilled placeholder text"

    return True, "Validation passed"


def package_skill(skill_path: str, output_dir: str = None) -> Path | None:
    """
    Package a skill folder into a .skill file.

    Args:
        skill_path: Path to the skill folder
        output_dir: Optional output directory

    Returns:
        Path to the created .skill file, or None if error
    """
    skill_path = Path(skill_path).resolve()

    # Validate folder exists
    if not skill_path.exists():
        print(f"Error: Skill folder not found: {skill_path}")
        return None

    if not skill_path.is_dir():
        print(f"Error: Path is not a directory: {skill_path}")
        return None

    # Run validation
    print("Validating skill...")
    valid, message = validate_skill(skill_path)
    if not valid:
        print(f"Validation failed: {message}")
        return None
    print(f"{message}\n")

    # Determine output location
    skill_name = skill_path.name
    if output_dir:
        output_path = Path(output_dir).resolve()
    else:
        output_path = Path.cwd()

    output_path.mkdir(parents=True, exist_ok=True)
    skill_filename = output_path / f"{skill_name}.zip"

    # Create the zip file
    try:
        with zipfile.ZipFile(skill_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for file_path in skill_path.rglob('*'):
                if file_path.is_file():
                    # Skip hidden files and common junk
                    if any(part.startswith('.') for part in file_path.parts):
                        continue
                    if file_path.name in ['__pycache__', '.DS_Store', 'Thumbs.db']:
                        continue

                    # Calculate relative path within the zip
                    arcname = file_path.relative_to(skill_path.parent)
                    zipf.write(file_path, arcname)
                    print(f"  Added: {arcname}")

        print(f"\nSuccessfully packaged skill to: {skill_filename}")
        return skill_filename

    except Exception as e:
        print(f"Error creating zip file: {e}")
        return None


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    skill_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"Packaging skill: {skill_path}")
    if output_dir:
        print(f"   Output directory: {output_dir}")
    print()

    result = package_skill(skill_path, output_dir)
    sys.exit(0 if result else 1)


if __name__ == "__main__":
    main()
````
