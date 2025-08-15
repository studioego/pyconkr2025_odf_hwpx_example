import zipfile
import sys
from xml.etree import ElementTree as ET

def inspect_odf_content(odf_path):
    try:
        with zipfile.ZipFile(odf_path, 'r') as zf:
            xml = zf.read("content.xml").decode("utf-8", errors="replace")
            root = ET.fromstring(xml)
            NS = {"text":"urn:oasis:names:tc:opendocument:xmlns:text:1.0", "office":"urn:oasis:names:tc:opendocument:xmlns:office:1.0"}

            params = []
            for el in root.findall(".//text:p", NS) + root.findall(".//text:h", NS):
                txt = "".join(el.itertext()).strip()
                if txt:
                    params.append(txt)
            print("\n".join(params))

    except FileNotFoundError:
        print(f"Error: ODF file not found at {odf_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python odf_inspector.py <odf_file_path>")
        sys.exit(1)
    odf_path = sys.argv[1]
    inspect_odf_content(odf_path)