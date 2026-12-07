import pytest
from httpx import AsyncClient


@pytest.mark.route
async def test_demo_page(client: AsyncClient) -> None:
    resp = await client.get("/demo")
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/html")


@pytest.mark.route
async def test_demo_uses_vendored_speech_lib(client: AsyncClient) -> None:
    """The demo must not load @readium/speech from a CDN: upstream dep releases broke it once."""
    html = (await client.get("/demo")).text
    assert "esm.sh" not in html
    assert "/demo/vendor/readium-speech-0.18.0.mjs" in html
    lib = await client.get("/demo/vendor/readium-speech-0.18.0.mjs")
    assert lib.status_code == 200
    assert lib.headers["content-type"].startswith("text/javascript")
    assert "ReadiumSpeechNavigator" in lib.text
