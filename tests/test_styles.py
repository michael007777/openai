from comic_generator.styles import AVAILABLE_STYLES


def test_prompts_include_subject():
    style = AVAILABLE_STYLES[0]
    prompt = style.build_prompt("赛博骑士")
    assert "赛博骑士" in prompt


def test_palettes_are_not_empty():
    assert all(style.palette for style in AVAILABLE_STYLES)
