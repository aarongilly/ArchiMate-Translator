import xml.etree.ElementTree as ET

# Open and parse the XML file
tree = ET.parse('./data/model.xml')
root = tree.getroot()

# These are all plain dicts/lists, so the debugger renders them well
root_tag = root.tag
root_attrs = root.attrib          # regular dict ✓
children = list(root)             # regular list ✓
child_tags = [c.tag for c in root]
child_attrs = [c.attrib for c in root]

# Build a full dict tree you can drill into in the debugger
def elem_to_dict(elem):
    return {
        "tag": elem.tag,
        "attrib": elem.attrib,
        "text": elem.text and elem.text.strip(),
        "children": [elem_to_dict(c) for c in elem]
    }

tree_dict = elem_to_dict(root)  # ← set breakpoint here, then inspect tree_dict
print("Done parsing XML into dict tree.")

