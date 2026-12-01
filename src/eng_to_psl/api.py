"""HTTP API: one English sentence (or short text) in, PSL gloss out.

Run:  uv run uvicorn eng_to_psl.api:app
"""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import Annotated, Any

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

from .lexicon import OovPolicy
from .pipeline import Translator

MAX_CHARS = 1000


class GlossRequest(BaseModel):
    text: str = Field(min_length=1, max_length=MAX_CHARS, examples=["I was not eating food."])
    oov: OovPolicy = Field(
        default="lemma",
        description="Words with no known sign: 'lemma' emits the uppercase English lemma, "
        "'fingerspell' spells them (A*L*I). Proper nouns are always fingerspelled.",
    )


class GlossResponse(BaseModel):
    gloss: str = Field(description="PSL gloss; sentences are separated by ' // '.")
    sentences: list[str]
    version: dict[str, str]
    debug: list[dict[str, Any]] | None = None


_translator: Translator | None = None


def get_translator() -> Translator:
    global _translator
    if _translator is None:
        _translator = Translator()
    return _translator


@asynccontextmanager
async def lifespan(_: FastAPI):
    get_translator()  # load spaCy once at startup, not on the first request
    yield


app = FastAPI(
    title="eng-to-psl",
    summary="English sentence -> Pakistan Sign Language gloss (an intermediate notation, "
    "not a translation).",
    lifespan=lifespan,
)


@app.post("/gloss", response_model=GlossResponse, response_model_exclude_none=True)
def gloss(
    req: GlossRequest,
    debug: Annotated[bool, Query(description="Include fired rules and lexicon coverage.")] = False,
) -> GlossResponse:
    t = get_translator()
    result = t.gloss(req.text, oov=req.oov)
    return GlossResponse(
        gloss=result.gloss,
        sentences=[s.gloss for s in result.sentences],
        version=t.version_info(),
        debug=[s.trace() for s in result.sentences] if debug else None,
    )


@app.get("/healthz")
def healthz() -> dict[str, Any]:
    return {"status": "ok", "version": get_translator().version_info()}
