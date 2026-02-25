import os
from os.path import abspath
import uno
from com.sun.star.beans import PropertyValue

# Environment setup
os.environ["UNO_PATH"] = "/usr/lib/libreoffice/program"
os.environ["HOME"] = "/tmp"

replacement_values = {
    "{{osoite}}": "Esimerkkikatu 12",
    "{{postinumero}}": "00100"
}

# --- Connect to LibreOffice ---
local_ctx = uno.getComponentContext()
resolver = local_ctx.ServiceManager.createInstanceWithContext(
    "com.sun.star.bridge.UnoUrlResolver", local_ctx
)

ctx = resolver.resolve(
    "uno:socket,host=0.0.0.0,port=2002;urp;StarOffice.ComponentContext"
)

smgr = ctx.ServiceManager
desktop = smgr.createInstanceWithContext(
    "com.sun.star.frame.Desktop", ctx
)

# --- Open template ---
template_path = abspath("/app/templates/opdtestitemplate.odp")
template_url = uno.systemPathToFileUrl(template_path)

presentation = desktop.loadComponentFromURL(
    template_url, "_blank", 0, ()
)

# --- Replace placeholders ---
slide = presentation.getDrawPages().getByIndex(0)

for i in range(slide.getCount()):
    shape = slide.getByIndex(i)
    if hasattr(shape, "String"):
        for placeholder, value in replacement_values.items():
            if placeholder in shape.String:
                shape.String = shape.String.replace(placeholder, value)

# --- Save new ODP ---
odp_output_path = abspath("/app/output/generated_presentation.odp")
odp_output_url = uno.systemPathToFileUrl(odp_output_path)

presentation.storeToURL(odp_output_url, ())

# --- Export PDF ---
pdf_output_path = abspath("/app/output/generated_presentation.pdf")
pdf_output_url = uno.systemPathToFileUrl(pdf_output_path)

pdf_props = (
    PropertyValue(Name="FilterName", Value="impress_pdf_Export"),
)

presentation.storeToURL(pdf_output_url, pdf_props)

# --- Close ---
presentation.close(True)

print("Generated files:")
print("-", odp_output_path)
print("-", pdf_output_path)