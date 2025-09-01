import aiohttp
from fastapi import APIRouter, Depends
from fastapi.params import Body
from fastapi.responses import RedirectResponse
from typing import Annotated

import jwt

from config.config import settings
from utils.oauthj_google import generate_oauth_google_url

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.get("/google/url")
async def get_google_oauth_url():
    uri = generate_oauth_google_url()
    return RedirectResponse(uri, status_code=302)


@router.get("/google/callback")
async def google_oauth_callback(
    code: Annotated[str, Body(embed=True)]
):
    google_token_url = "https://oauth2.googleapis.com/token"

    async with aiohttp.ClientSession() as session:
        async with session.post(
            google_token_url,
            data={
                "code": code,
                "client_id": settings.OAUTH_GOOGLE_CLIENT_ID,
                "client_secret": settings.OAUTH_GOOGLE_CLIENT_SECRET,
                "redirect_uri": "http://localhost:3000/auth/google",
                "grant_type": "authorization_code",
                "code": code
            }
        ) as resp:
            res = await resp.json()
            print(res)

            id_token = res.get("id_token")
            user_data = jwt.decode(
                id_token,
                algorithms=["RS256"],
                options={"verify_aud": False}
            )
            return {
                "user": user_data,
            }
