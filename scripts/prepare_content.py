"""Build the website's product data and web images from the project sources.

Usage: python3 scripts/prepare_content.py /path/to/project-files

Reads only public-safe fields. Prices, VAT, price-list reference codes,
carton quantities and unverified certification claims are never copied.
"""
import json
import sys
from pathlib import Path

from PIL import Image

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files")
ROOT = Path(__file__).resolve().parent.parent
OUT_IMG = ROOT / "public" / "images"
OUT_DATA = ROOT / "src" / "data" / "products.json"

CAT = "catalogue/images/"
PH = "assets/product-photos/"

CATEGORIES = [
    {"id": "medical-gloves", "brand": "HandCare", "name": "Medical gloves",
     "blurb": "Examination, surgical and polythene gloves for clinical, lab and food work."},
    {"id": "work-gloves", "brand": "HandCare", "name": "Industrial & work gloves",
     "blurb": "Knitted, coated, rubber and leather gloves for farms, factories and sites."},
    {"id": "first-aid", "brand": "HealthCare", "name": "First aid kits",
     "blurb": "Personal, wall-mountable and occupational kits for vehicles, shops and workplaces."},
    {"id": "clinical-disposables", "brand": "HealthCare", "name": "Medical disposables",
     "blurb": "Masks, hair nets, shoe covers, aprons, bandages, gauze swabs and adult diapers."},
    {"id": "safety-gear", "brand": "HealthCare", "name": "Safety gear",
     "blurb": "Respiratory, eye and hearing protection, and high-visibility vests."},
    {"id": "thermometers", "brand": "HealthCare", "name": "Thermometers",
     "blurb": "Non-contact infra-red thermometers for clinics, homes and workplaces."},
    {"id": "rubber-bands", "brand": "HealthCare", "name": "Rubber bands",
     "blurb": "Natural and blue rubber bands in bulk for flower farms, packaging and banks."},
]

LATEX = "Contains natural rubber latex, which may cause allergic reactions in some people."

# Curated from the Product Catalogue 2026 (v1.1). Only catalogue facts.
PRODUCTS = [
    dict(id="hc-latex-exam-powdered", cat="medical-gloves", name="Latex Examination Gloves, Powdered",
         summary="Non-sterile, powdered latex examination gloves for everyday clinical and lab work.",
         specs={"Material": "Natural rubber latex", "AQL": "1.5", "Sterile": "No, non-sterile", "Powder": "Powdered"},
         sizes=["S", "M", "L"], uses=["Hospitals and clinics", "Laboratories", "Doctors and dentists", "Food processing"],
         latex=True, single_use=True,
         images=[PH + "gloves-medical/handcare-latex-exam-powdered-box-front.jpg", CAT + "latex-exam-gloves.png"]),
    dict(id="hc-latex-exam-powderfree", cat="medical-gloves", name="Latex Examination Gloves, Powder Free",
         summary="Textured, powder-free latex examination gloves with low protein content.",
         specs={"Material": "Natural rubber latex", "AQL": "1.5", "Sterile": "No, non-sterile", "Powder": "Powder free", "Surface": "Textured"},
         sizes=["S", "M", "L"], uses=["Hospitals and clinics", "Laboratories", "Doctors and dentists", "Food processing"],
         latex=True, single_use=True,
         images=[PH + "gloves-medical/handcare-latex-exam-powderfree-box-front.jpg", CAT + "latex-exam-gloves.png"]),
    dict(id="hc-nitrile-exam-powderfree", cat="medical-gloves", name="Nitrile Examination Gloves, Powder Free",
         summary="Latex-free nitrile examination gloves with finger-textured grip.",
         specs={"Material": "Nitrile (latex free)", "AQL": "1.5", "Sterile": "No, non-sterile", "Powder": "Powder free", "Surface": "Finger textured"},
         sizes=["M", "L"], uses=["Hospitals and clinics", "Laboratories", "Doctors and dentists", "Food processing", "Cleaning"],
         single_use=True,
         images=[PH + "gloves-medical/handcare-nitrile-exam-powderfree-box-front.jpg", CAT + "nitrile-exam-gloves.png"]),
    dict(id="hc-latex-surgical-sterile", cat="medical-gloves", name="Latex Surgical Gloves, Sterile",
         summary="Sterile, anatomically shaped latex surgical gloves, packed in pairs.",
         specs={"Material": "Natural rubber latex", "AQL": "1.5", "Sterile": "Yes", "Shape": "Anatomic", "Surface": "Micro-rough"},
         sizes=["7.0", "7.5", "8.0"], uses=["Surgery", "Hospitals and clinics", "Laboratories", "Doctors and dentists"],
         latex=True, single_use=True,
         images=[PH + "gloves-medical/handcare-latex-surgical-sterile-box-front.jpg", CAT + "latex-surgical-gloves.png"]),
    dict(id="hc-polythene-gloves", cat="medical-gloves", name="Polythene Gloves",
         summary="Clear disposable polythene gloves for hygiene, food handling and dispensing.",
         specs={"Material": "Polythene", "Colour": "Clear"},
         sizes=["Large"], uses=["Hygiene", "Food handling", "Wet handling", "Packaging", "Dispensing"],
         single_use=True,
         images=[CAT + "polythene-gloves.png", CAT + "packaging-hdpe-polythene-gloves-pack.png"]),
    dict(id="hc-cotton-knitted", cat="work-gloves", name="Cotton Knitted Gloves",
         summary="Plain-knit cotton gloves for light handling and warehouse work.",
         specs={"Material": "Cotton, plain knit"},
         sizes=["Standard"], uses=["General handling", "Warehouses", "Agriculture", "Packaging"],
         images=[CAT + "cotton-knitted-gloves.png"]),
    dict(id="hc-diamond-grip-topaz", cat="work-gloves", name="Diamond Grip Topaz Gloves",
         summary="Latex-coated work gloves with a diamond-textured palm for a sure grip.",
         specs={"Liner": "Polycotton", "Coating": "Latex palm", "Grip": "Diamond textured"},
         sizes=["M", "L", "XL"], uses=["General handling", "Warehouses", "Agriculture", "Construction", "Maintenance", "Transport", "Refuse collection"],
         latex=True,
         images=[PH + "gloves-industrial/handcare-diamond-grip-topaz-pair.jpg", PH + "gloves-industrial/handcare-diamond-grip-topaz-single.jpg"]),
    dict(id="hc-diamond-grip-topaz-cold", cat="work-gloves", name="Cold Room Topaz Gloves",
         summary="Lined, latex-coated gloves made for cold rooms and pack houses.",
         specs={"Lining": "Lined for warmth", "Coating": "Latex palm"},
         sizes=["L"], uses=["Cold rooms", "Pack houses"],
         latex=True,
         images=[CAT + "topaz-cold-room-gloves.png"]),
    dict(id="hc-nitrile-industrial-gloves", cat="work-gloves", name="Nitrile Industrial Gloves, 13\"",
         summary="Flock-lined nitrile gauntlets for food processing, cleaning and chemical handling.",
         specs={"Material": "Nitrile, flock lined", "Length": "13\""},
         sizes=["XL"], uses=["Food processing", "General industry", "Cleaning", "Chemical handling"],
         images=[CAT + "nitrile-industrial-gloves.png"]),
    dict(id="hc-household-gloves", cat="work-gloves", name="Household Gloves",
         summary="Flock-lined, medium-weight rubber gloves in three colours.",
         specs={"Lining": "Flock lined", "Weight": "Medium", "Colours": "Yellow, blue, pink"},
         sizes=["S", "M", "L", "XL"], uses=["Domestic cleaning", "Food processing", "Industry", "Handling"],
         latex=True,
         images=[PH + "gloves-industrial/handcare-household-glove-yellow.jpg", PH + "gloves-industrial/handcare-household-glove-pink.jpg"]),
    dict(id="hc-industrial-gloves", cat="work-gloves", name="Industrial Gloves, Double Face",
         summary="Heavy-duty double-face rubber gloves in three weights and lengths.",
         specs={"Face": "Double face", "Options": "110g 14\", 250g 16\", 300g 18\""},
         sizes=["XL"], uses=["Domestic", "Industry", "Construction", "Agriculture", "Maintenance", "Cleaning"],
         latex=True,
         images=[PH + "gloves-industrial/handcare-industrial-rubber-glove-110g.jpg", PH + "gloves-industrial/handcare-industrial-rubber-gauntlet-250g.jpg", PH + "gloves-industrial/handcare-industrial-rubber-gauntlet-300g.jpg"]),
    dict(id="hc-leather-14", cat="work-gloves", name="Leather Gloves 14\", Weld Plus",
         summary="Split-leather welding gloves in grey and yellow.",
         specs={"Material": "Split leather", "Length": "14\"", "Colour": "Grey / yellow"},
         sizes=["14\""], uses=["Welding", "Hot works", "Construction", "Agriculture", "Maintenance"],
         images=[CAT + "leather-gloves-14in-weld-plus.png"]),
    dict(id="hc-leather-16-double-palm", cat="work-gloves", name="Leather Gloves 16\", Double Palm Weld Plus",
         summary="Longer split-leather welding gloves with a reinforced double palm.",
         specs={"Material": "Split leather, double palm", "Length": "16\"", "Colour": "Red / yellow"},
         sizes=["16\""], uses=["Welding", "Hot works", "Construction", "Agriculture", "Maintenance"],
         images=[CAT + "leather-gloves-16in-double-palm.png"]),
    dict(id="hc-rigger-leather", cat="work-gloves", name="Double Palm Rigger Gloves, Leather",
         summary="Chrome split-leather rigger gloves for general site work.",
         specs={"Material": "Chrome split leather", "Palm": "Double"},
         sizes=["Standard"], uses=["General handling", "Construction", "Agriculture", "Maintenance"],
         images=[]),
    dict(id="hc-adult-diapers", cat="clinical-disposables", name="Adult Diapers",
         summary="Day and night adult diapers in three waist fits.",
         specs={"Use": "Day and night", "Medium": "32\"–44\" waist", "Large": "40\"–56\" waist", "X-Large": "52\"–68\" waist"},
         sizes=["M", "L", "XL"], uses=["Hospitals and clinics", "Home care"],
         single_use=True,
         images=[PH + "medical-disposables/healthcare-adult-diapers-l.jpg", PH + "medical-disposables/healthcare-adult-diapers-m.jpg", PH + "medical-disposables/healthcare-adult-diapers-xl.jpg"]),
    dict(id="hc-firstaid-personal", cat="first-aid", name="First Aid Kit, Compact / Personal",
         summary="A compact 22-item kit sized for cars and vans.",
         specs={"Contents": "22 items", "Size": "Compact"},
         sizes=["Compact"], uses=["Cars", "Vans"],
         images=[PH + "first-aid/healthcare-first-aid-kit-personal.jpg", CAT + "first-aid-kit-compact-case.png"]),
    dict(id="hc-firstaid-general", cat="first-aid", name="First Aid Kit, Wall Mountable (PSV)",
         summary="A 25-item, wall-mountable kit in a plastic case, for PSVs, shops and homes.",
         specs={"Contents": "25 items", "Case": "Plastic, wall mountable", "Size": "Medium"},
         sizes=["Medium"], uses=["PSV vehicles", "Shops", "Cars", "Homes"],
         images=[PH + "first-aid/healthcare-first-aid-kit-psv.jpg", CAT + "first-aid-kit-wall-case.png"]),
    dict(id="hc-firstaid-industrial", cat="first-aid", name="First Aid Kit, Industrial / Occupational",
         summary="A 26-item occupational kit in a metal cabinet for workplaces and schools.",
         specs={"Contents": "26 items", "Case": "Metal cabinet", "Size": "Large"},
         sizes=["Large"], uses=["First aid rooms", "Industry", "Schools", "Offices"],
         images=[PH + "first-aid/healthcare-first-aid-kit-occupational.jpg"]),
    dict(id="hc-surgical-masks", cat="clinical-disposables", name="3 Ply Surgical Masks",
         summary="Three-ply disposable face masks with ear loops.",
         specs={"Layers": "3 ply", "Fastening": "Ear loop"},
         sizes=["Standard"], uses=["Hygiene", "Hospitals and clinics", "Laboratories", "Food processing"],
         single_use=True,
         images=[PH + "medical-disposables/healthcare-surgical-mask-on-model.jpg", PH + "medical-disposables/healthcare-3ply-surgical-mask-box-front.jpg"]),
    dict(id="hc-hair-nets", cat="clinical-disposables", name="Nurse Caps / Hair Nets 21\"",
         summary="Disposable 21\" bouffant caps in white and blue.",
         specs={"Size": "21\"", "Colours": "White, blue"},
         sizes=["21\""], uses=["Hygiene", "Hospitals and clinics", "Food processing", "Industry"],
         single_use=True,
         images=[PH + "medical-disposables/healthcare-bouffant-cap-blue-on-model.jpg", PH + "medical-disposables/healthcare-nurse-hair-nets-21in-blue-pack.jpg", PH + "medical-disposables/healthcare-nurse-hair-nets-21in-white-pack.jpg"]),
    dict(id="hc-shoe-covers", cat="clinical-disposables", name="Shoe Covers, PE",
         summary="Blue disposable plastic shoe covers for clean areas.",
         specs={"Material": "PE plastic", "Colour": "Blue"},
         sizes=["Standard"], uses=["Hygiene", "Hospitals and clinics", "Food processing", "Clean areas"],
         single_use=True,
         images=[PH + "medical-disposables/healthcare-shoe-covers-cpe-pack.jpg"]),
    dict(id="hc-polythene-aprons", cat="clinical-disposables", name="Polythene Aprons, Extra Long",
         summary="Extra-long disposable polythene aprons in blue.",
         specs={"Material": "Disposable polythene", "Length": "Extra long", "Colour": "Blue"},
         sizes=["Long"], uses=["Hygiene", "Hospitals and clinics", "Food processing", "Dispensing"],
         single_use=True,
         images=[PH + "medical-disposables/healthcare-polythene-apron-blue-on-model.png", PH + "medical-disposables/healthcare-apron-cap-shoe-covers-full-length.jpg"]),
    dict(id="hc-crepe-bandage", cat="clinical-disposables", name="Crepe Bandages",
         summary="Crepe bandages in three widths, each 4.5 m long.",
         specs={"Widths": "5 cm, 10 cm, 15 cm", "Length": "4.5 m"},
         sizes=["2\" (5 cm)", "4\" (10 cm)", "6\" (15 cm)"], uses=["Hospitals and clinics", "First aid"],
         images=[PH + "medical-disposables/healthcare-crepe-bandage-10cm.jpg", PH + "medical-disposables/healthcare-crepe-bandage-5cm.jpg", PH + "medical-disposables/healthcare-crepe-bandage-15cm.jpg"]),
    dict(id="hc-gauze-swabs", cat="clinical-disposables", name="Sterile Gauze Swabs",
         summary="Sterile 12-ply cotton gauze swabs, 10 x 10 cm, in packs of five.",
         specs={"Material": "100% cotton", "Ply": "12", "Size": "10 x 10 cm", "Sterile": "Yes", "Standard": "Type VIII, KS08-639"},
         sizes=["10 x 10 cm"], uses=["Hospitals and clinics", "First aid"],
         single_use=True,
         images=[CAT + "gauze-swabs.png"]),
    dict(id="hc-respirators", cat="safety-gear", name="Half Face Respirators",
         summary="Single and twin half-face respirators for chemical and industrial work.",
         specs={"Types": "Single or twin half face"},
         sizes=["Standard"], uses=["Chemical handling", "Industry", "Low-toxic environments"],
         images=[PH + "respiratory/twin-cartridge-respirator-on-model.jpg"]),
    dict(id="hc-dust-filter-mask", cat="safety-gear", name="Dust Filter Mask, Plastic",
         summary="A reusable blue plastic dust filter mask.",
         specs={"Colour": "Blue"},
         sizes=["Standard"], uses=["Industry", "Dust", "Cleaning", "Non-toxic environments"],
         images=[CAT + "dust-filter-plastic-mask-model.png"]),
    dict(id="hc-dust-masks", cat="safety-gear", name="Dust Masks",
         summary="Disposable dust masks in light and heavy gauge.",
         specs={"Grades": "Light gauge (blue box), heavy gauge (yellow box)"},
         sizes=["Standard"], uses=["Hygiene", "Industry", "Food", "Dust", "Cleaning"],
         single_use=True,
         images=[PH + "respiratory/healthcare-dust-mask-on-model.jpg", PH + "respiratory/healthcare-dust-filter-mask-grade-a-box-yellow.jpg"]),
    dict(id="hc-goggles", cat="safety-gear", name="Safety Goggles",
         summary="Standard and anti-mist safety goggles.",
         specs={"Types": "Standard, anti-mist"},
         sizes=["Standard"], uses=["Clinical", "Food handling", "Industry", "Laboratories"],
         images=[PH + "eye-protection/safety-goggles-on-model.jpg", PH + "eye-protection/safety-goggles-on-model-02.jpg"]),
    dict(id="hc-ear-muffs", cat="safety-gear", name="Ear Muffs",
         summary="Over-ear hearing protection for noisy workplaces.",
         specs={"Type": "Over-ear"},
         sizes=["Standard"], uses=["Industry", "Construction", "Workshops"],
         images=[PH + "hearing-protection/ear-muffs-on-model-front.jpg", PH + "hearing-protection/ear-muffs-on-model-side.jpg"]),
    dict(id="hc-ear-plugs", cat="safety-gear", name="Ear Plugs with Case",
         summary="Corded ear plugs supplied in a carry case.",
         specs={"Type": "Corded, with case"},
         sizes=["Standard"], uses=["Industry", "Construction", "Workshops"],
         images=[PH + "hearing-protection/corded-ear-plugs-on-model.jpg", CAT + "ear-plugs-case.png"]),
    dict(id="hc-hi-vis-vest", cat="safety-gear", name="High Visibility Vest",
         summary="Hi-vis vest with two bands of 3M reflective tape.",
         specs={"Tape": "3M reflective, 2 band"},
         sizes=["Standard"], uses=["Construction", "Transport", "Warehouses", "Events"],
         images=[]),
    dict(id="hc-thermometer-ir", cat="thermometers", name="Infra-red Thermometer",
         summary="A non-contact infra-red thermometer for quick temperature checks.",
         specs={"Type": "Non-contact infra-red"},
         sizes=["Standard"], uses=["Hospitals and clinics", "Homes", "Workplaces", "Industry"],
         images=[CAT + "infrared-thermometer.png"]),
    dict(id="hc-rubber-bands", cat="rubber-bands", name="Rubber Bands",
         summary="Natural and blue rubber bands, supplied in 25 kg sacks.",
         specs={"Qualities": "70% and 100%", "Colours": "Natural (all sizes), blue (16\")", "Pack": "25 kg sack"},
         sizes=["14\"", "16\"", "18\"", "32/16"], uses=["Flower packing", "Horticulture", "Packaging", "Banks"],
         latex=True,
         images=[CAT + "rubber-bands-natural.png", CAT + "rubber-bands-blue.png", CAT + "rubber-bands-25kg-sack.png"]),
]

COMPANY_IMAGES = {
    "premises": PH + "company/hcd-premises-and-delivery-vans.jpg",
    "van": PH + "company/hcd-delivery-van-door-detail.jpg",
}


def export(src_rel: str, dest_rel: str, max_side: int) -> str:
    src = SRC / src_rel
    dest = OUT_IMG / dest_rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg
    im = im.convert("RGB")
    im.thumbnail((max_side, max_side))
    im.save(dest, "WEBP", quality=80, method=4)
    return "/images/" + dest_rel


def main() -> None:
    catalogue = {p["id"]: p for p in json.loads((SRC / "catalogue/hcd-catalogue.json").read_text())["products"]}
    cats = {c["id"]: c for c in CATEGORIES}
    out = []
    for p in PRODUCTS:
        src = catalogue[p["id"]]
        assert src.get("status") != "likely_discontinued", p["id"]
        slug = p["id"].removeprefix("hc-")
        images = [export(path, f"products/{slug}-{i + 1}.webp", 1000) for i, path in enumerate(p["images"])]
        out.append({
            "slug": slug,
            "name": p["name"],
            "brand": cats[p["cat"]]["brand"],
            "category": p["cat"],
            "summary": p["summary"],
            "specs": [{"label": k, "value": v} for k, v in p["specs"].items()],
            "sizes": p["sizes"],
            "uses": p["uses"],
            "latex": p.get("latex", False),
            "latexNote": LATEX if p.get("latex") else None,
            "singleUse": p.get("single_use", False),
            "images": images,
        })
    company = {k: export(v, f"company/{k}.webp", 1920) for k, v in COMPANY_IMAGES.items()}
    OUT_DATA.parent.mkdir(parents=True, exist_ok=True)
    OUT_DATA.write_text(json.dumps({"categories": CATEGORIES, "products": out, "companyImages": company}, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(out)} products, {sum(len(p['images']) for p in out)} product images")


if __name__ == "__main__":
    main()
