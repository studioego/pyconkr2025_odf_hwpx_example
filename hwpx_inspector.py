import zipfile
import sys
from xml.etree import ElementTree as ET

def local(tag: str) -> str:
    # '{uri}name' -> 'name'
    return tag.split('}', 1)[1] if '}' in tag else tag

def node_text(e: ET.Element) -> str:
    out = []
    if e.text:
        out.append(e.text)
    return "".join(out)

def inspect_hwpx_content(hwpx_path):
    try:
        with zipfile.ZipFile(hwpx_path, 'r') as zf:
            xml = zf.read("Contents/section0.xml").decode("utf-8", errors="replace")
            root = ET.fromstring(xml)
            lines = []
            for p in root.iter():
                if local(p.tag) != "p":
                    continue

                # <hp:p>하위 <hp:run>에서 내부 텍스트를 담고 있음 
                parts = []
                has_run = False
                for node in p.iter():
                    if local(node.tag) == "run":
                        has_run = True
                        # run 내부의 <hp:t>, <hp:tab/>, <hp:lineBreak/> 등을 순서대로 처리
                        for child in list(node):
                            parts.append(node_text(child))

                if has_run:
                    txt = "".join(parts).strip()
                else:
                    # hp:run이 없으면 hp:p 전체에서 텍스트만 추출
                    txt = node_text(p).strip()

                if txt:
                    lines.append(txt)
            print("\n".join(lines))
    except FileNotFoundError:
        print(f"Error: HWPX file not found at {hwpx_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hwpx_inspector.py <hwpx_file_path>")
        sys.exit(1)
    hwpx_path = sys.argv[1]
    inspect_hwpx_content(hwpx_path)