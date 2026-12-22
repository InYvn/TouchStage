"""Offline checks for each ordering of a built-in and an external display."""


def verify_layout(c, layout):
    dest = layout["selected"]
    from touchstage_plugin.session import pair
    assert pair(layout)[0]["id"] == dest and pair(layout, True)[1]["id"] == dest
    assert c.deck and c.stage
    import dptouch_ink_text as text
    assert text.binary().is_file()


def presenter_fits(layout):
    from touchstage_plugin.session import pair
    return bool(pair(layout))
