import sys, types
from types import SimpleNamespace as NS

# helper_func imports config (needs env vars) and pyrogram; stub config for the unit test.
sys.modules.setdefault("config", types.SimpleNamespace(
    FORCE_SUB_CHANNEL=0, ADMINS=[], AUTO_DELETE_TIME=0, AUTO_DEL_SUCCESS_MSG=""))
sys.path.insert(0, ".")
from helper_func import build_caption

def msg(caption=None, **media):
    base = dict(document=None, video=None, audio=None, animation=None)
    base.update(media)
    return NS(caption=NS(html=caption) if caption else None, **base)

TPL = "{filename}\n\n{previouscaption}"

def test_document():
    m = msg("hi", document=NS(file_name="a.pdf"))
    assert build_caption(m, TPL) == "a.pdf\n\nhi"

def test_video_and_audio_now_use_template():
    assert build_caption(msg(None, video=NS(file_name="v.mp4")), TPL) == "v.mp4\n\n"
    assert build_caption(msg("x", audio=NS(file_name="s.mp3")), TPL) == "s.mp3\n\nx"

def test_no_template_keeps_original():
    assert build_caption(msg("keep", document=NS(file_name="a")), None) == "keep"

def test_photo_keeps_original():
    assert build_caption(msg("pic"), TPL) == "pic"

def test_unknown_placeholder_does_not_raise():
    m = msg("c", document=NS(file_name="a.pdf"))
    assert build_caption(m, "{filename} {oops}") == "a.pdf {oops}"

def test_broken_template_falls_back():
    m = msg("c", document=NS(file_name="a.pdf"))
    assert build_caption(m, "{filename") == "c"
    assert build_caption(m, "{0}") == "c"
