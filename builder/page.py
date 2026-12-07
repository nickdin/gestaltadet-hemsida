"""The frame every page of the home page shares: the header with the menu, the stylesheets and the licence."""

from html import escape

from builder.catalogue import ADDRESS

SITE = "https://gestaltadet.se/"

FOOTER = (
    'Licens: <a href="https://creativecommons.org/licenses/by/4.0/deed.sv">CC BY 4.0</a>. '
    "Använd och bygg vidare, med GestaltaDet och Nicklas Grandin som källa."
)


def page(address: str, title: str, main: str) -> str:
    """A whole page. `address` is where it lies under the site's root, "" for the first page or "om-mig/".

    Links within the home page are relative, so the same build works on gestaltadet.se and on a trial address under a folder.
    """
    root = "../" * address.count("/") or "./"
    static = root.removeprefix("./") + "static/"
    tab = "GestaltaDet" if not address else f"{title} - GestaltaDet"
    menu = "\n".join(
        _choice(href, label, current)
        for href, label, current in (
            (root, "Artiklar", not address),
            (ADDRESS, "Katalog", False),
            (root.removeprefix("./") + "om-mig/", "Om mig", address == "om-mig/"),
        )
    )
    return f"""<!DOCTYPE html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(tab)}</title>
<link rel="canonical" href="{SITE}{address}">
<link rel="stylesheet" href="{static}page.css">
<link rel="stylesheet" href="{static}grafisk-profil.css">
</head>
<body>
<header>
<p class="site"><a href="{root}">GestaltaDet</a></p>
<nav>
{menu}
</nav>
</header>
<main>
{main}</main>
<footer>
<p>{FOOTER}</p>
</footer>
</body>
</html>
"""


def _choice(href: str, label: str, current: bool) -> str:
    mark = ' aria-current="page"' if current else ""
    return f'<a href="{href}"{mark}>{label}</a>'
