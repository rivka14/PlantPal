"""Supabase Storage (bucket `plant-photos`, path `{user_id}/{uuid}.jpg`).

Render's filesystem is ephemeral — photos live only in Supabase Storage.
TODO(phase 2): create signed upload URLs and signed read URLs.
"""

PHOTO_BUCKET = "plant-photos"
