import os
from os.path import abspath
import uno
from com.sun.star.beans import PropertyValue

os.environ["HOME"] = "/tmp"

replacement_values = {
    "{{PVM}}": "Esimerkkikatu 12",
    "{{kohteennimi}}": "Testitie Oy 50",
    "{{KOHTEENNIMI}}": "Testitie Oy 50",
    "{{postinumero_toimipaikka}}": "10101 Oulu",
    "{{kohteenosoite}}": "Testitie 50"
}

# --- Connect via socket (same as your ODP script) ---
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
template_path = abspath("/app/templates/odtskriptitesti.odt")
template_url = uno.systemPathToFileUrl(template_path)

document = desktop.loadComponentFromURL(
    template_url, "_blank", 0, ()
)

# --- Replace placeholders ---
for placeholder, value in replacement_values.items():
    search = document.createSearchDescriptor()
    search.SearchString = placeholder

    found = document.findFirst(search)
    while found:
        found.String = value
        found = document.findNext(found.End, search)

# --- Save ODT ---
odt_output_path = abspath("/app/output/generated_document.odt")
odt_output_url = uno.systemPathToFileUrl(odt_output_path)

document.storeToURL(odt_output_url, ())

# --- Export PDF ---
pdf_output_path = abspath("/app/output/generated_document.pdf")
pdf_output_url = uno.systemPathToFileUrl(pdf_output_path)

pdf_props = (
    PropertyValue(Name="FilterName", Value="writer_pdf_Export"),
)

document.storeToURL(pdf_output_url, pdf_props)

document.close(True)

print("Generated files:")
print("-", odt_output_path)
print("-", pdf_output_path)