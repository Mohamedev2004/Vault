---
tags: [vfx, texture, vfx-studio, test]
asset_id: 14198246675
date: 2026-11-11
status: test, awaiting review
---

# TEXTURE_TEST_001: Images/0037 (Fire, 4x4)

![Original texture](14198246675_Images-0037.png)

English copy of the single-texture test. Back to [[Fire and Flames - Plugin Textures]] · [[Plugin Texture Index]].

## Identity

| Field | Value |
|---|---|
| Name (VFX Studio) | `Images/0037` |
| Image asset ID | **14198246675** |
| Plugin category | Textures › Fire |
| Keywords (plugin) | Fire, 4x4 |
| Roblox asset type | AssetTypeId **1** = Image (official description: "Decal Image") |
| Creator | Quantum1zed (user 221293052) |
| Created / updated | 2023-07-26 |
| For sale / Creator Store | No (`IsForSale: false`) |

### How the ID was verified
1. In VFX Studio, hovering the tile opens a popup showing **Name `Images/0037`**, **ID `14198246675`** and Keywords `Fire, 4x4`. See `screenshot_studio_asset_id.jpg` and the zoom `screenshot_studio_asset_id_zoom.jpg`.
2. In the same screenshot, the Properties panel of the ParticleEmitter `Images/0037` (under `Workspace.VFX_HostPart.VFX_Attachment`) shows `Texture = rbxassetid://14198246675`. Same number.
3. The public API `economy.roblox.com/v2/assets/14198246675/details` returns `Name: "Images/0037"` and `AssetTypeId: 1`. Name and type match what Studio shows.

## BloxToolbox result
- Page: `bloxtoolbox.com/pages/tools/asset-id-lookup.html`. I pasted `14198246675` and pressed Enter.
- The site showed **"Asset ID 14198246675"** with the buttons *Open on Creator Store*, *Open on Avatar Marketplace* and *Copy ID* (`screenshot_bloxtoolbox_result.jpg`).
- **Important limit:** BloxToolbox only extracts the ID. It shows no image, name, creator or file and offers no download. The site accepting the input proves nothing about the asset.
- *Open on Creator Store* (`create.roblox.com/store/asset/14198246675`) returns **404 Page Not Found** (`screenshot_creatorstore_404.jpg`). This is consistent with a private or non-distributed Image, which has no public Store page.

## Original file
- Source: `assetdelivery.roblox.com/v1/assetId/14198246675`, a public endpoint that answered with `assetTypeId: 1`, `isArchived: false` and an expiring `fts.rbxcdn.com` CDN link.
- The CDN sends the file gzip-compressed for transport only. Once decoded, the bytes start with the PNG signature `89 50 4E 47`. No conversion or re-encoding was done.

| Field | Value |
|---|---|
| File | `14198246675_Images-0037.png` |
| Format | PNG, RGBA mode |
| Resolution | **1024 × 1024** (4×4 grid, 256 × 256 frames) |
| Size | 759,911 bytes |
| SHA-256 | `007853aaa9f7ae3d1cf8b6ee17d9627d6c785759d08b250d1af0bfc1fa6ae0d7` |

The same hash was measured again on the copy in this folder and on the file downloaded independently for the VFX Studio Fire category (now `Fire and Flames/Plugin Textures/originals/14198246675.png`, see [[Fire and Flames - Plugin Textures]]), on 2026-11-11.

## Transparency (measured with PIL)
- Real alpha channel, values 0 to 255.
- 50.99 % of pixels fully transparent, 16.72 % opaque, 32.28 % semi-transparent (soft edges).
- Per-frame coverage, in % of visible pixels, row by row:
  - row 1: about 53–55
  - row 2: about 53–58
  - row 3: about 34–43
  - row 4: 23 → 6.5

  The flame dissolves in the last frames: the animation is meant for FlipbookMode **OneShot**.

## Visual description
- **Shape:** 16-frame flipbook of a stylised cartoon/anime flame burst. Sharp, pointed outlines with curved flame tongues and "hook" silhouettes.
  - Frames 1–4: compact, full mass with small variations.
  - Frames 5–8: the mass opens up and splits into separate tongues.
  - Frames 9–16: it breaks into thinner and thinner shards and sickles, ending with a few scattered fragments.
- **Colour:** the body is **pure white** (RGB 255,255,255), so the texture is meant to be coloured by the ParticleEmitter `Color`. The edges carry a thin **chromatic aberration** (red/magenta fringes on one side, green/cyan and blue on the other). That is why 56 % of the visible pixels have chroma above 30 even though the average is grey-white. With a warm tint the fringes stay visible as a coloured "glitch" edge.
- **Gradients:** none inside. The fill is flat; the only gradient is in the semi-transparent halo at the edges, a few pixels wide.
- **Edges:** clean and anti-aliased, with a slight soft glow outward. No black outline.
- **Margins:** frames leave transparent space around the shape, so there is little risk of bleeding between adjacent frames.

Preview on checkerboard, black and midnight blue: ![Preview](screenshot_texture_original_preview.png)

## Screenshots
- Asset ID in Studio: ![Studio](screenshot_studio_asset_id.jpg)
- Popup zoom: ![Zoom](screenshot_studio_asset_id_zoom.jpg)
- BloxToolbox result: ![BloxToolbox](screenshot_bloxtoolbox_result.jpg)
- Creator Store (404): ![404](screenshot_creatorstore_404.jpg)
- Obsidian render of the original Italian note in the LihFolk vault: ![Render](screenshot_obsidian_render_lihfolk.jpg)

## Problems found
- BloxToolbox does not retrieve the image: it only extracts the ID and provides two links. The Creator Store link gives 404 for this asset type. The original had to come from Roblox's public assetdelivery endpoint.
- In the built-in browser the site's button opens a new tab, which was blocked. I opened the same URL (`create.roblox.com/store/asset/14198246675`) by navigating directly.
- The name `Images/0037` is an internal pack name, not a descriptive one.
- A ParticleEmitter `Images/0037` was already present inside `VFX_HostPart` in Studio, so the popup showed "Replace" instead of "Insert". During this test I clicked **neither** Insert nor Replace and changed nothing in the place.

## Verification (Phase 4)
- [x] The popup ID matches the ParticleEmitter `Texture` in Properties and the name/type returned by the API.
- [x] The lookup result shows the same ID 14198246675. BloxToolbox gives no data of its own about the asset, so the confirmation comes from the Roblox API.
- [x] The downloaded file is the original 1024² PNG with alpha preserved. The SHA-256 of the vault copy matches the download.
- [x] All files are in this folder.
- [x] The original Italian note was checked in Obsidian (LihFolk vault, 2026-11-11).
- [x] This English copy renders in the `game` vault with the embedded texture (checked 2026-11-11): ![Render in game vault](screenshot_obsidian_render_game.jpg)
