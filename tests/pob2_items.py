from xml.etree import ElementTree as ET


def equip_items(root, items):
    items_el, iset = root.find("Items"), root.find("Items/ItemSet")
    for idx, (slot, raw) in enumerate((items or {}).items(), start=1):
        ET.SubElement(items_el, "Item", id=str(idx)).text = raw
        slot_el = iset.find(f"Slot[@name='{slot}']")
        if slot_el is not None:
            slot_el.set("itemId", str(idx))
        else:
            ET.SubElement(iset, "Slot", name=slot, itemId=str(idx))
