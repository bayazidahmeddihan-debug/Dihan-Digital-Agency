"""Builds an Elementor (free) page template JSON for the PJJ home page.

Recreates the original pjj-home-elementor.html design with native Elementor
containers + widgets so every section is drag-and-drop editable.
"""
import json, math, random, sys

random.seed(20261011)
_used = set()


def eid():
    while True:
        v = "%07x" % random.randrange(16 ** 7)
        if v not in _used:
            _used.add(v)
            return v


# ---------- brand ----------
GOLD, GOLD_BRIGHT, GOLD_SOFT = "#D4B056", "#FFBF33", "#FFF7E6"
TEAL, ONYX, FRESH, FRESH_SOFT = "#005F5F", "#010C11", "#1DB395", "#E7F6F2"
CREAM, BORDER, MUTED, NAV = "#FBF7F0", "#E9DFCC", "#6E6E6E", "#31302C"
WHITE = "#FFFFFF"
SORA, INTER = "Sora", "Inter"
BOXED = 1240

IMG = "https://media.base44.com/images/public/6acbb0d9ac553fb743646129/"
LOGO = IMG + "ca2033d23_PjjLogoDesign.jpeg"
HERO_IMG = IMG + "68f8322a3_generated_image.png"
TEAM_IMG = IMG + "c9b387f61_generated_image.png"
FINISH_IMG = IMG + "f80cf42ed_generated_image.png"
ISO_IMG = IMG + "7b0a8a60d_image.png"
SMAS_IMG = IMG + "8a605e71f_image.png"

PHONE1, PHONE1_URL = "+44 7919 275003", "tel:+447919275003"
PHONE2, PHONE2_URL = "+44 1617 063523", "tel:+441617063523"
EMAIL, EMAIL_URL = "info@pjjcleaningservices.co.uk", "mailto:info@pjjcleaningservices.co.uk"
WA_URL = "https://wa.me/447919275003"
FB_URL = "https://www.facebook.com/profile.php?id=61575076177544"
IG_URL = "https://www.instagram.com/pjjcleaningservices/"
CONTACT = "/contact-us/"


# ---------- value helpers ----------
def px(v, unit="px"):
    return {"unit": unit, "size": v, "sizes": []}


def dim(t, r=None, b=None, l=None, unit="px"):
    r = t if r is None else r
    b = t if b is None else b
    l = r if l is None else l
    return {"unit": unit, "top": str(t), "right": str(r), "bottom": str(b), "left": str(l),
            "isLinked": t == r == b == l}


def gap(v):
    return {"unit": "px", "size": v, "column": str(v), "row": str(v), "isLinked": True}


def link(url):
    ext = "on" if url.startswith("http") else ""
    return {"url": url, "is_external": ext, "nofollow": "", "custom_attributes": ""}


def icon(name):
    if not name:
        return {"value": "", "library": ""}
    lib = "fa-brands" if name.startswith("fab ") else "fa-solid"
    return {"value": name, "library": lib}


def typo(prefix, family, size, weight="400", lh=None, ls=None, transform=None, t=None, m=None):
    p = prefix + "_" if prefix else ""
    d = {p + "typography": "custom", p + "font_family": family,
         p + "font_size": px(size), p + "font_weight": str(weight)}
    if t is not None:
        d[p + "font_size_tablet"] = px(t)
    if m is not None:
        d[p + "font_size_mobile"] = px(m)
    if lh is not None:
        d[p + "line_height"] = px(lh, "em")
    if ls is not None:
        d[p + "letter_spacing"] = px(ls)
    if transform:
        d[p + "text_transform"] = transform
    return d


# ---------- element helpers ----------
def widget(wtype, settings):
    return {"id": eid(), "elType": "widget", "isInner": False, "settings": settings,
            "elements": [], "widgetType": wtype}


def con(children, inner=True, direction="column", gap_px=20, **s):
    settings = {"content_width": "full", "flex_direction": direction, "flex_gap": gap(gap_px),
                "padding": dim(0)}
    settings.update(s)
    return {"id": eid(), "elType": "container", "isInner": inner, "settings": settings,
            "elements": children}


def grid(children, cols, cols_t, cols_m, gap_px=20, **s):
    n = len(children)
    settings = {"container_type": "grid", "content_width": "full",
                "grid_columns_grid": px(cols, "fr"), "grid_columns_grid_tablet": px(cols_t, "fr"),
                "grid_columns_grid_mobile": px(cols_m, "fr"),
                "grid_rows_grid": px(math.ceil(n / cols), "fr"),
                "grid_rows_grid_tablet": px(math.ceil(n / cols_t), "fr"),
                "grid_rows_grid_mobile": px(math.ceil(n / cols_m), "fr"),
                "grid_gaps": {"unit": "px", "column": str(gap_px), "row": str(gap_px), "isLinked": True},
                "grid_auto_flow": "row", "padding": dim(0)}
    settings.update(s)
    return {"id": eid(), "elType": "container", "isInner": True, "settings": settings,
            "elements": children}


def section(title, children, bg=WHITE, el_id="", pad=(104, 80, 72), gap_px=0, **s):
    settings = {"_title": title, "content_width": "boxed", "boxed_width": px(BOXED),
                "flex_direction": "column", "flex_gap": gap(gap_px), "html_tag": "section",
                "background_background": "classic", "background_color": bg,
                "padding": dim(pad[0], 22), "padding_tablet": dim(pad[1], 22),
                "padding_mobile": dim(pad[2], 18)}
    if el_id:
        settings["_element_id"] = el_id
    settings.update(s)
    return {"id": eid(), "elType": "container", "isInner": False, "settings": settings,
            "elements": children}


def split(left, right, lw, rw, gap_px=60, align="center", stack_gap=40, **s):
    """Two columns on desktop, stacked on tablet + phone."""
    left["settings"].update({"width": px(lw, "%"), "width_tablet": px(100, "%"),
                             "width_mobile": px(100, "%")})
    right["settings"].update({"width": px(rw, "%"), "width_tablet": px(100, "%"),
                              "width_mobile": px(100, "%")})
    return con([left, right], direction="row", gap_px=gap_px, flex_direction_tablet="column",
               flex_direction_mobile="column", flex_gap_tablet=gap(stack_gap),
               flex_align_items=align, flex_justify_content="space-between",
               flex_wrap="nowrap", **s)


def heading(text, tag="h2", size=36, color=ONYX, weight="800", family=SORA, transform=None,
            lh=1.07, ls=None, t=None, m=None, align=None, **s):
    st = {"title": text, "header_size": tag, "title_color": color}
    st.update(typo("typography", family, size, weight, lh, ls, transform, t, m))
    if align:
        st["align"] = align
    if "margin" in s:
        s["_margin"] = s.pop("margin")
    st.update(s)
    return widget("heading", st)


def h2(text, color=ONYX, **s):
    return heading(text, "h2", 36, color, "800", SORA, "uppercase", 1.07, -0.3, 30, 25, **s)


def text(html, size=15, color=MUTED, lh=1.6, weight="400", family=INTER, **s):
    st = {"editor": html, "text_color": color, "paragraph_spacing": px(0)}
    st.update(typo("typography", family, size, weight, lh, None, None))
    st.update(s)
    return widget("text-editor", st)


def eyebrow(label, outline=False, fresh=False):
    st = {"title": label, "header_size": "div", "title_color": GOLD,
          "_element_width": "auto", "_flex_align_self": "flex-start",
          "_padding": dim(6, 16), "_border_radius": dim(999),
          "_background_background": "classic", "_background_color": ONYX}
    st.update(typo("typography", SORA, 10, "700", 1.3, 2.2, "uppercase"))
    if outline:
        st.update({"_background_color": "rgba(0,0,0,0)", "_border_border": "solid",
                   "_border_width": dim(1), "_border_color": GOLD})
    return widget("heading", st)


def button(label, url, kind="gold", ico="fas fa-arrow-right", size=13, pad=(14, 26), **s):
    st = {"text": label, "link": link(url), "selected_icon": icon(ico), "icon_align": "row-reverse",
          "icon_indent": px(9), "border_radius": dim(999), "text_padding": dim(pad[0], pad[1]),
          "background_background": "classic", "button_background_hover_background": "classic"}
    st.update(typo("typography", SORA, size, "700", 1.2, 0.3))
    if kind == "gold":
        st.update({"button_text_color": ONYX, "background_color": GOLD, "hover_color": ONYX,
                   "button_background_hover_color": GOLD_BRIGHT,
                   "button_hover_box_shadow_box_shadow_type": "yes",
                   "button_hover_box_shadow_box_shadow": {"horizontal": 0, "vertical": 12, "blur": 28,
                                                          "spread": -12, "color": "rgba(1,12,17,0.45)"}})
    elif kind == "outline":
        st.update({"button_text_color": ONYX, "background_color": WHITE, "hover_color": WHITE,
                   "button_background_hover_color": ONYX, "border_border": "solid",
                   "border_width": dim(1), "border_color": ONYX, "button_hover_border_color": ONYX})
    if not ico:
        st["selected_icon"] = icon("")
    st.update(s)
    return widget("button", st)


def link_button(label, url, color=TEAL, hover=ONYX, **s):
    """Small uppercase 'Learn more ->' text link."""
    st = {"text": label, "link": link(url), "selected_icon": icon("fas fa-arrow-right"),
          "icon_align": "row-reverse", "icon_indent": px(8), "text_padding": dim(0),
          "background_background": "classic", "background_color": "rgba(0,0,0,0)",
          "button_background_hover_background": "classic",
          "button_background_hover_color": "rgba(0,0,0,0)",
          "button_text_color": color, "hover_color": hover}
    st.update(typo("typography", SORA, 11, "700", 1.2, 2, "uppercase"))
    st.update(s)
    return widget("button", st)


def icon_list(items, view="traditional", text_color=ONYX, icon_color=TEAL, size=14, space=10,
              icon_size=14, weight="400", hover=None, **s):
    st = {"view": view, "icon_list": [
        {"_id": eid(), "text": t, "selected_icon": icon(i), "link": link(u) if u else link("")}
        for (t, i, u) in items],
        "icon_color": icon_color, "text_color": text_color, "icon_size": px(icon_size),
        "space_between": px(space), "text_indent": px(9)}
    if hover:
        st["text_color_hover"] = hover
        st["icon_color_hover"] = hover
    st.update(typo("icon_typography", INTER, size, weight, 1.6))
    st.update(s)
    return widget("icon-list", st)


def image(url, alt, height, radius, border=GOLD, t=None, m=None, **s):
    st = {"image": {"url": url, "id": "", "alt": alt, "source": "library"}, "image_size": "full",
          "width": px(100, "%"), "height": px(height), "object-fit": "cover",
          "image_border_border": "solid", "image_border_width": dim(1), "image_border_color": border,
          "image_border_radius": radius}
    if t:
        st["height_tablet"] = px(t)
    if m:
        st["height_mobile"] = px(m)
    st.update(s)
    return widget("image", st)


def icon_tile(name, bg=GOLD_SOFT, fg=TEAL, size=22, pad=13, radius=14):
    return widget("icon", {"selected_icon": icon(name), "view": "stacked", "shape": "square",
                           "primary_color": bg, "secondary_color": fg, "size": px(size),
                           "icon_padding": px(pad), "border_radius": dim(radius), "align": "left"})


def card(children, bg=WHITE, border=BORDER, radius=18, pad=26, gap_px=12, hover=True, **s):
    st = dict(background_background="classic", background_color=bg, border_border="solid",
              border_width=dim(1), border_color=border, border_radius=dim(radius), padding=dim(pad))
    if hover:
        st.update(border_hover_border="solid", border_hover_width=dim(1), border_hover_color=GOLD,
                  box_shadow_hover_box_shadow_type="yes",
                  box_shadow_hover_box_shadow={"horizontal": 0, "vertical": 20, "blur": 40, "spread": -26,
                                               "color": "rgba(1,12,17,0.5)"})
    st.update(s)
    return con(children, gap_px=gap_px, **st)


def section_head(eyebrow_label, title, intro=None, outline=False, title_color=ONYX, intro_color=MUTED):
    kids = [eyebrow(eyebrow_label, outline), h2(title, title_color)]
    if intro:
        kids.append(text("<p>%s</p>" % intro, 15, intro_color))
    return con(kids, gap_px=16, width=px(660), width_tablet=px(100, "%"), width_mobile=px(100, "%"))


# =====================================================================
# 1. TOP BAR
# =====================================================================
topbar = section("Top bar (contact + social)", [
    con([
        icon_list([(PHONE1, "fas fa-phone-alt", PHONE1_URL), (PHONE2, "fas fa-phone-alt", PHONE2_URL),
                   (EMAIL, "fas fa-envelope", EMAIL_URL)], view="inline",
                  text_color="rgba(255,255,255,0.8)", icon_color=GOLD, size=12, space=18, icon_size=12,
                  hover=GOLD_BRIGHT),
        widget("social-icons", {
            "social_icon_list": [
                {"_id": eid(), "social_icon": icon("fab fa-facebook-f"), "link": link(FB_URL)},
                {"_id": eid(), "social_icon": icon("fab fa-instagram"), "link": link(IG_URL)},
                {"_id": eid(), "social_icon": icon("fab fa-whatsapp"), "link": link(WA_URL)}],
            "shape": "circle", "align": "right", "icon_color": "custom",
            "icon_primary_color": "rgba(0,0,0,0)", "icon_secondary_color": "rgba(255,255,255,0.8)",
            "hover_primary_color": "rgba(0,0,0,0)", "hover_secondary_color": GOLD_BRIGHT,
            "icon_size": px(13), "icon_padding": px(0.3, "em"), "icon_spacing": px(8)}),
    ], direction="row", gap_px=18, flex_justify_content="space-between", flex_align_items="center",
        flex_wrap="wrap"),
], bg=ONYX, pad=(9, 9, 9), hide_mobile="hidden-mobile")

# =====================================================================
# 2. HEADER
# =====================================================================
NAV_ITEMS = [("Home", "/"), ("About us", "/about-us/"), ("Services", "/services/"),
             ("Reviews", "/customer-reviews/"), ("Blog", "/blogs/"), ("Join us", "/join-us/"),
             ("Contact", CONTACT)]
header = section("Header (logo + menu + button)", [
    con([
        con([
            image(LOGO, "PJJ Cleaning Services logo", 52, dim(14), border=BORDER,
                  width=px(52), _element_width="auto", _flex_align_self="center", image_border_width=dim(1),
                  _padding=dim(5), _background_background="classic", _background_color=WHITE,
                  _border_radius=dim(14)),
            con([
                heading("Cleaning Services", "div", 15, ONYX, "700", SORA, "uppercase", 1.15, 1.5,
                        link=link("/")),
                heading("Sparkling &amp; Spotless", "div", 9.5, TEAL, "600", INTER, "uppercase", 1.2, 2.5),
            ], gap_px=4, width=px(100, "%"), _flex_size="none"),
        ], direction="row", gap_px=12, flex_align_items="center", flex_wrap="nowrap",
            width=px(260), width_tablet=px(100, "%"), width_mobile=px(100, "%"),
            flex_justify_content_tablet="center", flex_justify_content_mobile="center"),
        icon_list([(t, "", u) for t, u in NAV_ITEMS], view="inline", text_color=ONYX, icon_color=GOLD,
                  size=13, space=26, icon_size=0, weight="600", hover=TEAL,
                  icon_align_tablet="center", icon_align_mobile="center", space_between_mobile=px(16)),
        button("Book appointment", CONTACT, "gold", ico="", pad=(11, 20)),
    ], direction="row", gap_px=18, flex_justify_content="space-between", flex_align_items="center",
        flex_wrap="nowrap", flex_direction_tablet="column", flex_direction_mobile="column",
        flex_gap_tablet=gap(12)),
], bg=WHITE, pad=(12, 14, 14), border_border="solid", border_width=dim(0, 0, 1, 0),
    border_color=BORDER)

# =====================================================================
# 3. HERO
# =====================================================================
rating_card = text(
    '<p style="margin:0"><strong style="font-family:Sora,sans-serif;font-size:18px;color:#010C11">5.0</strong>'
    ' &nbsp;<span style="color:#D4B056;letter-spacing:2px">★★★★★</span></p>'
    '<p style="margin:4px 0 0;font-family:Sora,sans-serif;font-size:9.5px;font-weight:700;'
    'letter-spacing:.2em;text-transform:uppercase">Google rated</p>'
    '<p style="margin:10px 0 0">Rated five stars by homes and businesses across Greater Manchester.</p>',
    12, MUTED, 1.6,
    _position="absolute", _offset_orientation_h="start", _offset_x=px(20),
    _offset_orientation_v="end", _offset_y=px(20), _element_width="initial",
    _element_custom_width=px(250), _z_index=2,
    _background_background="classic", _background_color=WHITE, _padding=dim(20),
    _border_border="solid", _border_width=dim(1), _border_color=BORDER, _border_radius=dim(16),
    _box_shadow_box_shadow_type="yes",
    _box_shadow_box_shadow={"horizontal": 0, "vertical": 26, "blur": 45, "spread": -22,
                            "color": "rgba(1,12,17,0.55)"})

hero = section("Hero", [
    split(
        con([
            eyebrow("PJJ Cleaning Services · Manchester"),
            heading("Professional cleaning services in Manchester", "h1", 54, ONYX, "800", SORA,
                    "uppercase", 1.03, -1, 42, 31),
            text("<p>Your local cleaning company for homes, offices and commercial spaces across Greater "
                 "Manchester — reliable, eco-friendly cleaning tailored to you. From regular house cleans "
                 "and end-of-tenancy deep cleans to office, warehouse and post-construction handovers, plus "
                 "hospital-to-home deep cleans that help a patient return safely.</p>", 16, MUTED, 1.6,
                 _element_width="initial", _element_custom_width=px(560, "px"),
                 _element_custom_width_mobile=px(100, "%")),
            con([
                button("Get your free quote", CONTACT, "gold"),
                button("Call " + PHONE1, PHONE1_URL, "outline", ico="fas fa-phone-alt"),
            ], direction="row", gap_px=14, flex_wrap="wrap", margin=dim(8, 0, 0, 0)),
            icon_list([("5.0 Google reviews", "fas fa-star", "/customer-reviews/"),
                       ("DBS-checked &amp; fully insured", "fas fa-shield-alt", ""),
                       ("Eco-friendly products", "fas fa-leaf", "")], view="inline", text_color=ONYX,
                      icon_color=GOLD, size=14, space=28, icon_size=15, weight="500",
                      _margin=dim(12, 0, 0, 0), _padding=dim(22, 0, 0, 0), _border_border="solid",
                      _border_width=dim(1, 0, 0, 0), _border_color=BORDER),
        ], gap_px=22),
        con([
            image(HERO_IMG, "A spotless, sunlit open-plan home cleaned by PJJ Cleaning Services in Manchester",
                  520, dim(80, 32, 32, 32), t=430, m=320),
            rating_card,
        ], gap_px=0),
        52, 44),
], bg=WHITE, el_id="top", pad=(76, 60, 48))

# =====================================================================
# 4. FEATURE CARDS
# =====================================================================
def feature(ico, title, body, dark=False):
    return card([
        icon_tile(ico, ONYX if dark else GOLD_SOFT, GOLD if dark else TEAL),
        heading(title, "h3", 16, ONYX, "700", SORA, None, 1.3, margin=dim(6, 0, 0, 0)),
        text("<p>%s</p>" % body, 14),
    ])


features = section("Feature cards", [
    grid([
        feature("fas fa-sliders-h", "Customised cleaning plans",
                "We tailor every clean to suit your rooms, team, routine and the way you like things done."),
        feature("fas fa-leaf", "Eco-friendly cleaning",
                "Safe, non-toxic products that are kind to your family, your pets and the planet.", True),
        feature("fas fa-calendar-check", "Online booking &amp; management",
                "Request a clean in minutes and manage your visits without a string of phone calls."),
    ], 3, 2, 1),
], bg=CREAM)

# =====================================================================
# 5. SERVICES
# =====================================================================
SERVICES = [
    ("fas fa-home", "House &amp; residential cleaning",
     "Regular weekly or fortnightly cleaning for your home, tailored to your rooms, routine and preferences.",
     "/services/", False),
    ("fas fa-spray-can", "Deep cleaning",
     "A top-to-bottom intensive clean — including hospital-to-home deep cleans that help a patient return safely.",
     "/services/", True),
    ("fas fa-key", "End of tenancy cleaning",
     "Deposit-back standard cleans for flats and houses across Greater Manchester, ready for inspection.",
     "/end-of-tenancy-cleaning-manchester/", False),
    ("fas fa-building", "Office cleaning",
     "Daily, weekly or out-of-hours cleaning that keeps your workplace fresh and client-ready.",
     "/office-cleaning-in-manchester/", True),
    ("fas fa-hard-hat", "Post-construction cleaning",
     "Dust, debris and builder's residue cleared for a spotless, handover-ready finish.",
     "/post-construction-cleaning-manchester/", False),
    ("fas fa-bed", "Airbnb &amp; short-let cleaning",
     "Fast turnaround cleans with fresh linens and a welcoming finish between every guest.",
     "/airbnb-cleaning-manchester/", True),
    ("fas fa-hands-wash", "Site welfare cleaning",
     "Welfare units, cabins and canteens kept hygienic, tidy and compliant on site.",
     "/site-welfare-cleaning-manchester/", False),
    ("fas fa-warehouse", "Warehouse cleaning",
     "High-level and floor cleaning for warehouses, industrial units and storage spaces.",
     "/warehouse-cleaning-manchester/", True),
    ("fas fa-graduation-cap", "School &amp; clinic cleaning",
     "Careful, scheduled cleaning for schools, nurseries, clinics and care settings.",
     "/school-cleaning-manchester/", False),
]


def service_card(ico, title, body, url, dark):
    return card([
        icon_tile(ico, ONYX if dark else GOLD_SOFT, GOLD if dark else TEAL),
        heading(title, "h3", 16, ONYX, "700", SORA, None, 1.3, link=link(url), title_hover_color=TEAL,
                margin=dim(6, 0, 0, 0)),
        text("<p>%s</p>" % body, 14, _flex_size="grow"),
        link_button("Learn more", url, _margin=dim(8, 0, 0, 0)),
    ])


services = section("Services", [
    section_head("What we do", "Cleaning services for homes and businesses",
                 "From a regular house clean to a full post-construction handover, we cover every kind of "
                 "clean across Greater Manchester — with a vetted, insured team and eco-friendly products."),
    grid([service_card(*s) for s in SERVICES], 3, 2, 1, margin=dim(44, 0, 0, 0)),
    text('<p>Not sure which clean you need? <a href="/contact-us/" style="font-weight:600;color:#005F5F;'
         'text-decoration:underline;text-decoration-color:#D4B056;text-decoration-thickness:2px;'
         'text-underline-offset:3px">Tell us what\'s going on</a> and we\'ll recommend the right service.</p>',
         14, MUTED, _margin=dim(34, 0, 0, 0)),
], bg=WHITE, el_id="services")

# =====================================================================
# 6. WHY US
# =====================================================================
POINTS = [
    ("fas fa-map-marker-alt", "Trusted local experts",
     "Proud Manchester locals serving Trafford, Stockport, Hulme, Altrincham and beyond."),
    ("fas fa-user-shield", "Professional team",
     "DBS-checked, fully trained and insured cleaners you can trust in your space."),
    ("fas fa-leaf", "Eco-friendly products",
     "Safe, non-toxic products for your family, pets and the planet — with no drop in quality."),
    ("fas fa-clock", "Flexible scheduling",
     "Evenings and weekends available, with punctuality we guarantee every visit."),
    ("fas fa-tags", "Transparent pricing",
     "Clear, honest quotes with no hidden fees and no surprises on the invoice."),
    ("fas fa-award", "100% satisfaction guarantee",
     "If anything isn't perfect, tell us and we'll put it right — that's our promise."),
]


def point(ico, title, body):
    st = {"selected_icon": icon(ico), "view": "default", "title_text": title, "description_text": body,
          "position": "left", "position_tablet": "left", "position_mobile": "left", "title_size": "h3", "text_align": "left", "content_vertical_alignment": "top",
          "primary_color": TEAL, "icon_size": px(18), "icon_space": px(12), "title_bottom_space": px(4),
          "title_color": ONYX, "description_color": MUTED}
    st.update(typo("title_typography", SORA, 14, "700", 1.35))
    st.update(typo("description_typography", INTER, 14, "400", 1.6))
    return widget("icon-box", st)


why = section("Why choose us", [
    split(
        con([
            image(TEAM_IMG, "The PJJ Cleaning Services team in uniform in a bright Manchester office", 450,
                  dim(32, 32, 80, 32), m=320),
            heading("Insured &amp; DBS-checked", "div", 11, GOLD, "700", SORA, "uppercase", 1.3, 1.8,
                    _position="absolute", _offset_orientation_h="end", _offset_x_end=px(16),
                    _offset_orientation_v="end", _offset_y=px(24), _element_width="auto", _z_index=2,
                    _background_background="classic", _background_color=ONYX, _padding=dim(15, 20),
                    _border_radius=dim(16)),
        ], gap_px=0),
        con([
            eyebrow("Why choose us"),
            h2("The clean team you can trust"),
            text("<p>Whether it's a family home, a busy office or a site handover, our Manchester team turns "
                 "up on time, works to a plan and leaves your space genuinely spotless.</p>", 15),
            grid([point(*p) for p in POINTS], 2, 2, 1, gap_px=24, margin=dim(18, 0, 0, 0)),
        ], gap_px=16),
        48, 47, gap_px=70),
], bg=CREAM, el_id="why-us")

# =====================================================================
# 7. ACCREDITATIONS
# =====================================================================
def checklist(items, color=TEAL, line=BORDER):
    return icon_list([(t, "fas fa-check", "") for t in items], text_color=ONYX, icon_color=color, size=14,
                     space=10, icon_size=12, _margin=dim(8, 0, 0, 0), _padding=dim(20, 0, 0, 0),
                     _border_border="solid", _border_width=dim(1, 0, 0, 0), _border_color=line)


def small_eyebrow(label, color=GOLD):
    return heading(label, "div", 10, color, "700", SORA, "uppercase", 1.3, 2.2, margin=dim(12, 0, 0, 0))


def badge(url, alt):
    return image(url, alt, 80, dim(0), border="rgba(0,0,0,0)", width=px(160),
                 **{"object-fit": "contain", "align": "left", "image_border_border": "none"})


acc = section("Accreditations", [
    section_head("Accreditations", "Certified, assessed and insured",
                 "Independent accreditation you can check — recognised UK standards for quality, environmental "
                 "care and health &amp; safety, plus vetted, fully insured cleaners on every job."),
    grid([
        card([
            badge(ISO_IMG, "Citation ISO Certification badge"),
            small_eyebrow("Citation ISO Certification"),
            heading("Integrated management system", "h3", 20, ONYX, "800", SORA, "uppercase", 1.2, -0.2),
            text("<p>Independently certified against three international standards, covering the way we "
                 "manage quality, our environmental impact and occupational health &amp; safety.</p>", 14),
            checklist(["ISO 9001:2015 — quality", "ISO 14001:2015 — environment",
                       "ISO 45001:2018 — health &amp; safety"]),
        ], radius=18),
        card([
            badge(SMAS_IMG, "SMAS Worksafe badge"),
            small_eyebrow("SMAS Worksafe"),
            heading("SSIP registered contractor", "h3", 20, ONYX, "800", SORA, "uppercase", 1.2, -0.2),
            text("<p>Assessed by SMAS against the SSIP Core Criteria, so facilities teams and site managers "
                 "can verify our health &amp; safety arrangements before we start on site.</p>", 14),
            checklist(["Health &amp; safety assessed", "Verified SSIP member scheme"]),
        ], radius=18),
        card([
            icon_tile("fas fa-user-shield", WHITE, FRESH, size=34, pad=23, radius=18),
            small_eyebrow("Insurance &amp; vetting", FRESH),
            heading("DBS-checked &amp; fully insured", "h3", 20, ONYX, "800", SORA, "uppercase", 1.2, -0.2),
            text("<p>Everyone who works in your home or premises is DBS-checked, trained to our standards and "
                 "covered by our public liability insurance — so you can hand over your keys with "
                 "confidence.</p>", 14),
            checklist(["Public liability insurance held", "DBS-checked, trained cleaners",
                       "Uniformed teams you can recognise"], FRESH, FRESH),
        ], bg=FRESH_SOFT, border=FRESH_SOFT, radius=18),
    ], 3, 2, 1, margin=dim(44, 0, 0, 0)),
], bg=WHITE, el_id="accreditations")

# =====================================================================
# 8. OFFER BAND
# =====================================================================
offer = section("Offer band (30% off)", [
    con([
        con([
            eyebrow("Membership offer", outline=True),
            heading("Take 30% off your first membership", "h2", 38, WHITE, "800", SORA, "uppercase", 1.07,
                    -0.3, 32, 27, margin=dim(4, 0, 0, 0)),
            text("<p>Set up a regular weekly, fortnightly or monthly clean at your home or workplace and save "
                 "30% on your first membership. Same team, same standards, every visit.</p>", 14,
                 "rgba(255,255,255,0.75)", _element_width="initial", _element_custom_width=px(640),
                 _element_custom_width_mobile=px(100, "%")),
        ], gap_px=16, width=px(70, "%"), width_tablet=px(100, "%"), width_mobile=px(100, "%")),
        button("Claim my 30% off", CONTACT, "gold"),
    ], direction="row", gap_px=30, flex_justify_content="space-between", flex_align_items="center",
        flex_direction_tablet="column", flex_direction_mobile="column", flex_align_items_tablet="flex-start",
        flex_align_items_mobile="flex-start"),
], bg=ONYX, el_id="offer", pad=(80, 60, 60))

# =====================================================================
# 9. REVIEWS
# =====================================================================
REVIEWS = [
    ("I had an excellent experience with this cleaning company. The team is very professional, punctual and "
     "pays great attention to detail. My house was left spotless, smelling fresh and perfectly organised. "
     "Highly recommend their top-quality services.", "Leo Adams", "October 2025"),
    ("I hired PJJ Cleaning Services for end of tenancy cleaning in Salford and I'm genuinely impressed. The "
     "team arrived right on time, brought all their own professional tools and transformed the flat into a "
     "spotless space — even the oven and bathroom tiles looked brand new.", "Charity Ani", "October 2025"),
    ("Fantastic experience with PJJ Cleaning Services. We booked them for our office cleaning in Baguley and "
     "the results were amazing — the office looked fresh, tidy and ready for clients. It's rare to find such "
     "a dedicated cleaning service in Manchester.", "Ellen Kuntua Blankson", "October 2025"),
    ("I hired PJJ Cleaning Services for a house deep cleaning in Blackley and they exceeded my expectations. "
     "The team was well-prepared, used eco-friendly products and worked with great attention to detail. "
     "I've already booked them again for monthly cleans.", "Geraldine Akosa Amaniampong", "October 2025"),
    ("The team arrived on time and was very friendly and professional. They tackled every corner of my home "
     "with meticulous attention to detail. I recommend their services to anyone looking for a spotless and "
     "reliable cleaning service.", "Joed g", "September 2025"),
]


def review(quote, name, date):
    return card([
        heading("“", "div", 44, GOLD, "700", SORA, None, 0.7),
        text("<p>%s</p>" % quote, 14, _flex_size="grow"),
        heading("★★★★★", "div", 15, GOLD, "400", INTER, None, 1, 2, margin=dim(6, 0, 0, 0)),
        con([
            heading(name, "div", 14, ONYX, "700", SORA, None, 1.3),
            text("<p>%s · Google review</p>" % date, 12),
        ], gap_px=3, padding=dim(16, 0, 0, 0), border_border="solid", border_width=dim(1, 0, 0, 0),
            border_color=BORDER),
    ], border_border="solid", border_width=dim(3, 1, 1, 1), border_color=BORDER)


reviews = section("Google reviews", [
    section_head("Google reviews", "Rated five stars across Greater Manchester",
                 "Real feedback from homeowners, landlords, offices and site managers we clean for — collected "
                 "from our Google reviews."),
    grid([review(*r) for r in REVIEWS], 3, 2, 1, margin=dim(44, 0, 0, 0)),
    button("Read all reviews", "/customer-reviews/", "outline", _margin=dim(34, 0, 0, 0),
           _element_width="auto", _flex_align_self="flex-start"),
], bg=WHITE, el_id="reviews")

# =====================================================================
# 10. SERVICE AREAS
# =====================================================================
AREAS = ["Manchester City Centre", "Ardwick", "Fallowfield", "Hulme", "Trafford", "Didsbury",
         "Chorlton-cum-Hardy", "Wythenshawe", "Eccles", "Stretford", "Sale", "Manchester Airport",
         "Altrincham", "Stockport", "Cheadle", "Wilmslow"]
CHIP = ('<span style="display:inline-block;margin:0 6px 10px 0;padding:9px 16px;border:1px solid #E9DFCC;'
        'border-radius:999px;background:#FFFFFF;color:#010C11;font-size:13px;font-weight:500;'
        'line-height:1.3">%s</span>')
MAP = ('<iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d152058.46793374425!2d-2.24803365!'
       '3d53.4521314!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x12ff44dc7307361%3A0xb456eab9bcc9a6a8!'
       '2sPJJ%20Cleaning%20Services%20%E2%80%93%20House%20%26%20Office%20Cleaning%20in%20Manchester!5e0!3m2!'
       '1sen!2suk!4v1791735432383!5m2!1sen!2suk" title="PJJ Cleaning Services service area on Google Maps" '
       'style="display:block;width:100%;height:420px;border:0" loading="lazy" allowfullscreen '
       'referrerpolicy="strict-origin-when-cross-origin"></iframe>')

areas = section("Service areas", [
    split(
        con([
            eyebrow("Coverage"),
            h2("Service areas we cover"),
            text("<p>We're proud to offer professional cleaning across Manchester and nearby locations, bringing "
                 "spotless results to homes, offices, schools, warehouses and construction sites throughout the "
                 "region.</p>", 15),
            text("<p>%s</p>" % "".join(CHIP % a for a in AREAS), 13, ONYX, 1.3, _margin=dim(18, 0, 0, 0)),
            icon_list([("Wherever you are in Greater Manchester, our expert cleaners are just a call away — ready "
                        "to deliver eco-friendly, high-quality cleaning you can trust.",
                        "fas fa-map-marker-alt", "")], text_color=MUTED, icon_color=TEAL, size=14,
                      icon_size=14, _margin=dim(10, 0, 0, 0)),
        ], gap_px=16),
        con([widget("html", {"html": MAP})], gap_px=0, border_border="solid", border_width=dim(1),
            border_color=GOLD, border_radius=dim(32, 80, 32, 32), overflow="hidden"),
        53, 40, gap_px=70),
], bg=CREAM, el_id="areas")

# =====================================================================
# 11. FAQ
# =====================================================================
FAQS = [
    ("Which areas in Manchester do you cover?",
     "We proudly serve Manchester City Centre, Ardwick, Fallowfield, Hulme, Trafford, Didsbury, "
     "Chorlton-cum-Hardy, Wythenshawe, Eccles, Stretford, Sale, Manchester Airport, Altrincham, Stockport, "
     "Cheadle, Wilmslow and the surrounding areas across Greater Manchester."),
    ("Are your cleaners insured and vetted?",
     "Yes. All our cleaners are fully insured, DBS-checked and thoroughly trained to deliver the highest "
     "standards of service and security."),
    ("What cleaning services do you offer?",
     "Residential and house cleaning, deep cleaning, office cleaning, end-of-tenancy cleaning, "
     "post-construction cleaning, warehouse cleaning, site welfare cleaning, school and clinic cleaning, and "
     "Airbnb cleaning."),
    ("Do you use eco-friendly cleaning products?",
     "We do. We prioritise the health of your family, pets and the environment by using safe, non-toxic, "
     "eco-friendly products, without compromising on quality."),
    ("Can you accommodate short-notice cleaning requests?",
     "We understand that life can be unpredictable. Wherever possible we'll do our best to fit in urgent "
     "requests — contact us directly and we'll see what we can arrange."),
    ("What makes PJJ Cleaning Services different?",
     "Our commitment to quality, local expertise, a vetted professional team, an eco-friendly approach, "
     "transparent pricing and a 100% satisfaction guarantee set us apart as a cleaning company Manchester "
     "residents choose."),
    ("Do you offer regular cleaning contracts?",
     "Yes. We offer flexible cleaning contracts for both residential and commercial clients, including daily, "
     "weekly, fortnightly and monthly schedules tailored to your needs."),
]
toggle_st = {"tabs": [{"_id": eid(), "tab_title": q, "tab_content": "<p>%s</p>" % a} for q, a in FAQS],
             "selected_icon": icon("fas fa-plus"), "selected_active_icon": icon("fas fa-minus"),
             "title_html_tag": "h3", "faq_schema": "yes", "border_width": px(0), "border_color": BORDER,
             "space_between": px(0), "title_background": "rgba(0,0,0,0)", "title_color": ONYX,
             "tab_active_color": TEAL, "title_padding": dim(20, 0), "icon_align": "right",
             "icon_color": GOLD, "icon_active_color": GOLD, "content_background_color": "rgba(0,0,0,0)",
             "content_color": MUTED, "content_padding": dim(0, 0, 20, 0),
             "_border_border": "solid", "_border_width": dim(0), "_css_classes": "pjj-faq"}
toggle_st.update(typo("title_typography", SORA, 15, "700", 1.4))
toggle_st.update(typo("content_typography", INTER, 14, "400", 1.6))

faq = section("FAQs", [
    split(
        con([
            eyebrow("FAQs"),
            h2("Questions, answered"),
            text("<p>The things people ask us most before booking. If yours isn't here, ask us when you "
                 "request a quote — we're happy to help.</p>", 15),
        ], gap_px=16),
        con([widget("toggle", toggle_st)], gap_px=0),
        40, 54, gap_px=70, align="flex-start", stack_gap=36),
], bg=WHITE, el_id="faq")

# =====================================================================
# 12. FREE QUOTE (button -> /contact-us/) + aside
# =====================================================================
steps_html = "".join(
    '<p style="display:flex;gap:12px;margin:0 0 16px"><span style="flex:0 0 auto;display:inline-grid;'
    'place-items:center;width:28px;height:28px;border-radius:50%%;border:1px solid #D4B056;'
    'font-family:Sora,sans-serif;font-size:12px;font-weight:700;color:#D4B056">%d</span>'
    '<span>%s</span></p>' % (i + 1, s) for i, s in enumerate([
        "Send us your details on our contact page — it takes about a minute.",
        "We review what you need and call or email you back, usually the same day.",
        "We agree a date, time and price, then confirm your visit."]))

quote = section("Free quote (button goes to Contact page)", [
    split(
        card([
            eyebrow("Free quote"),
            h2("Get your free quote", margin=dim(4, 0, 0, 0)),
            text("<p>Tell us what needs cleaning and we'll come back with a clear, no-obligation price. No hidden "
                 "fees, no pressure — just an honest quote from a local Manchester team.</p>", 14,
                 _element_width="initial", _element_custom_width=px(540),
                 _element_custom_width_mobile=px(100, "%")),
            icon_list([("Free, no-obligation price", "fas fa-check", ""),
                       ("Reply usually the same day", "fas fa-check", ""),
                       ("No hidden fees, no marketing lists", "fas fa-check", "")],
                      text_color=ONYX, icon_color=TEAL, size=14, space=10, icon_size=12,
                      _margin=dim(8, 0, 0, 0), _padding=dim(20, 0), _border_border="solid",
                      _border_width=dim(1, 0, 1, 0), _border_color=BORDER),
            con([
                button("Request my free quote", CONTACT, "gold", size=14, pad=(16, 30)),
                button("Call " + PHONE1, PHONE1_URL, "outline", ico="fas fa-phone-alt", size=14, pad=(16, 28)),
            ], direction="row", gap_px=14, flex_wrap="wrap", margin=dim(10, 0, 0, 0)),
            text("<p>We only use your details to reply about your quote. No marketing lists, ever.</p>", 12),
        ], radius=24, pad=40, gap_px=16, hover=False, padding_mobile=dim(28),
            box_shadow_box_shadow_type="yes",
            box_shadow_box_shadow={"horizontal": 0, "vertical": 30, "blur": 60, "spread": -45,
                                   "color": "rgba(1,12,17,0.6)"}),
        con([
            card([
                image(FINISH_IMG, "A gleaming, dust-free finish left behind by the PJJ Cleaning Services team",
                      170, dim(0), border="rgba(0,0,0,0)", image_border_border="none"),
                con([
                    heading("The finish we leave behind", "h3", 16, ONYX, "700", SORA, None, 1.3),
                    text("<p>Every visit ends with a walk-through, so you know exactly what's been done and "
                         "what it cost.</p>", 14),
                ], gap_px=9, padding=dim(24)),
            ], radius=24, pad=0, gap_px=0, hover=False, overflow="hidden"),
            con([
                heading("What happens next", "h3", 11, GOLD, "700", SORA, "uppercase", 1.3, 2.4),
                text(steps_html, 14, "rgba(255,255,255,0.75)", 1.6, _margin=dim(8, 0, 0, 0)),
                icon_list([(PHONE1, "fas fa-phone-alt", PHONE1_URL), (PHONE2, "fas fa-phone-alt", PHONE2_URL),
                           (EMAIL, "fas fa-envelope", EMAIL_URL),
                           ("Message us on WhatsApp", "fab fa-whatsapp", WA_URL),
                           ("St. James's House, Floor 5, Suite 14, Pendleton Way, Salford, Greater Manchester, UK",
                            "fas fa-map-marker-alt", "")],
                          text_color="rgba(255,255,255,0.78)", icon_color=GOLD, size=14, space=13,
                          icon_size=14, hover=GOLD, _padding=dim(24, 0, 0, 0), _border_border="solid",
                          _border_width=dim(1, 0, 0, 0), _border_color="rgba(255,255,255,0.15)"),
            ], gap_px=12, background_background="classic", background_color=ONYX, border_radius=dim(24),
                padding=dim(28)),
        ], gap_px=22),
        55, 40, gap_px=56, align="flex-start", stack_gap=36),
], bg=CREAM, el_id="quote")

# =====================================================================
# 13. FOOTER
# =====================================================================
def footer_title(t):
    return heading(t, "h3", 11, GOLD, "700", SORA, "uppercase", 1.3, 2.4)


FOOT_LINK = dict(text_color="rgba(255,255,255,0.7)", icon_color=GOLD, size=14, space=10, icon_size=0,
                 hover=GOLD)
footer = section("Footer", [
    grid([
        con([
            image(LOGO, "PJJ Cleaning Services logo", 72, dim(16), border=WHITE, width=px(96),
                  _element_width="initial", _element_custom_width=px(120), _flex_align_self="flex-start", _padding=dim(12), _background_background="classic",
                  _background_color=WHITE, _border_radius=dim(16), **{"object-fit": "contain"}),
            text("<p>PJJ Cleaning Services is the trading name of PJ&amp;J Company Limited, registered in "
                 "England. Public liability insurance held.</p>", 14, "rgba(255,255,255,0.7)"),
            widget("social-icons", {
                "social_icon_list": [
                    {"_id": eid(), "social_icon": icon("fab fa-facebook-f"), "link": link(FB_URL)},
                    {"_id": eid(), "social_icon": icon("fab fa-instagram"), "link": link(IG_URL)},
                    {"_id": eid(), "social_icon": icon("fab fa-whatsapp"), "link": link(WA_URL)}],
                "shape": "rounded", "align": "left", "icon_color": "custom",
                "icon_primary_color": "rgba(0,0,0,0)", "icon_secondary_color": GOLD,
                "hover_primary_color": GOLD, "hover_secondary_color": ONYX, "hover_border_color": GOLD,
                "icon_size": px(15), "icon_padding": px(0.75, "em"), "icon_spacing": px(12),
                "image_border_border": "solid", "image_border_width": dim(1),
                "image_border_color": "rgba(255,255,255,0.2)",
                "border_radius": dim(12)}),
        ], gap_px=20),
        con([footer_title("Services"),
             icon_list([("House &amp; residential cleaning", "", "/services/"),
                        ("Deep cleaning", "", "/services/"),
                        ("End of tenancy cleaning", "", "/end-of-tenancy-cleaning-manchester/"),
                        ("Office cleaning", "", "/office-cleaning-in-manchester/"),
                        ("Post-construction cleaning", "", "/post-construction-cleaning-manchester/"),
                        ("Airbnb &amp; short-let cleaning", "", "/airbnb-cleaning-manchester/"),
                        ("Site welfare cleaning", "", "/site-welfare-cleaning-manchester/"),
                        ("Warehouse cleaning", "", "/warehouse-cleaning-manchester/"),
                        ("School &amp; clinic cleaning", "", "/school-cleaning-manchester/")], **FOOT_LINK),
             ], gap_px=20),
        con([footer_title("Quick links"),
             icon_list([("Home", "", "/"), ("About us", "", "/about-us/"), ("Services", "", "/services/"),
                        ("Customer reviews", "", "/customer-reviews/"), ("Blogs", "", "/blogs/"),
                        ("Join us", "", "/join-us/"), ("Contact us", "", CONTACT),
                        ("30% off first membership", "", CONTACT)], **FOOT_LINK),
             ], gap_px=20),
        con([footer_title("Get in touch"),
             icon_list([("St. James's House, Floor 5, Suite 14, Pendleton Way, Salford, Greater Manchester, UK",
                         "fas fa-map-marker-alt", ""),
                        (EMAIL, "fas fa-envelope", EMAIL_URL), (PHONE2, "fas fa-phone-alt", PHONE2_URL),
                        (PHONE1, "fas fa-phone-alt", PHONE1_URL)],
                       text_color="rgba(255,255,255,0.7)", icon_color=GOLD, size=14, space=10, icon_size=14,
                       hover=GOLD),
             button("Get my free quote", CONTACT, "gold", _margin=dim(4, 0, 0, 0), _element_width="auto",
                    _flex_align_self="flex-start"),
             ], gap_px=20),
    ], 4, 2, 1, gap_px=44),
    con([
        text("<p>© 2026 PJJ Cleaning Services. All rights reserved.</p>", 12, "rgba(255,255,255,0.6)"),
        text("<p>Designed by Dihan Digital</p>", 12, "rgba(255,255,255,0.6)"),
    ], direction="row", gap_px=8, flex_justify_content="space-between", flex_wrap="wrap",
        margin=dim(56, 0, 0, 0), padding=dim(22, 0, 0, 0), border_border="solid",
        border_width=dim(1, 0, 0, 0), border_color="rgba(255,255,255,0.15)"),
], bg=ONYX, pad=(64, 56, 48), padding=dim(64, 22, 22, 22), padding_tablet=dim(56, 22, 22, 22),
    padding_mobile=dim(48, 18, 22, 18))

content = [topbar, header, hero, features, services, why, acc, offer, reviews, areas, faq, quote, footer]

template = {
    "title": "PJJ Home — Elementor (free)",
    "type": "page",
    "version": "0.4",
    "page_settings": {"template": "elementor_canvas", "hide_title": "yes",
                      "background_background": "classic", "background_color": WHITE},
    "content": content,
}

out = sys.argv[1]
with open(out, "w", encoding="utf-8") as f:
    json.dump(template, f, ensure_ascii=False, indent=1)


def count(els):
    n = 0
    for e in els:
        n += 1 + count(e["elements"])
    return n


print("elements:", count(content), "ids:", len(_used))
