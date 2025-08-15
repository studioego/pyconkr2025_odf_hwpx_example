import zipfile
import sys
from xml.etree import ElementTree as ET

def inspect_ooxml_content(ooxml_path):
    try:
        with zipfile.ZipFile(ooxml_path, 'r') as zf:
            xml = zf.read("word/document.xml").decode("utf-8", errors="replace")
            root = ET.fromstring(xml)
            NS = {"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

            params = []
            for el in root.findall(".//w:p", NS) + root.findall(".//w:h", NS):
                txt = "".join(el.itertext()).strip()
                if txt:
                    params.append(txt)
            print("\n".join(params))

    except FileNotFoundError:
        print(f"Error: OOXML file not found at {ooxml_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python docx_inspector.py <ooxml_file_path>")
        sys.exit(1)
    ooxml_path = sys.argv[1]
    inspect_ooxml_content(ooxml_path)