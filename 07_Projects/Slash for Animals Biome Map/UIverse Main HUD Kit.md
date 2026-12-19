# UIverse Main HUD Kit (free) — reference for the game UI

- Creator Store: https://create.roblox.com/store/asset/111515176976335/UIverse-Main-HUD-Kit-Free (asset 111515176976335)
- Kept inside the **ui** project: `ServerStorage.UIverseMainHUDKit` (~/Documents/UI/studio/ui.rbxlx)
- The Biome Map's MainHUD buttons were built from this kit (same `ButtonBackground` image rbxassetid://6927295847, same Shop 98532188147612 and Daily 109704925145696 icons).

## Install layout
1. `1 - Put in StarterGui` → MainHUD ScreenGui (HUDController, PanelController, HUDScale, LeftMenu, RightOffers, CashCounter, ButtonClicked, Windows, SettingsButton, Settings, ShopMenu, Toast)
2. `2 - Put in ReplicatedStorage` → HUDConfig (product/pass IDs, wheel, daily, playtime rewards), HUDRequest (RemoteFunction), HUDNotify (RemoteEvent), GiftRowTemplate
3. `3 - Put in ServerScriptService` → HUDServer (DataStore saving)

Windows: Rewards, Codes, Daily, Time, Wheel, Gift + ShopMenu, Settings, Toast.

## Button anatomy (Frame with attribute `HUDButton`)
OuterStroke (black, 4) · ButtonBackground ImageLabel (6927295847) + BackgroundGradient (dark grey, rot 90) + InnerStroke w/ gradient + BackgroundHighlights CanvasGroup (narrow + wide diagonal highlight) · Icon ImageLabel · Label TextLabel + TextOutline · ButtonScale UIScale · HitTarget TextButton (full size, transparent).

## Behaviour (HUDController attributes)
- Hover: ButtonScale → **1.08**, icon leans **-12°**, Quad Out **0.18 s**, hover sound rbxassetid://88442833509532 vol 0.5
- Press: ButtonScale → **0.92** in 0.08 s, press sound rbxassetid://106984966606682 vol 0.5
- Touch-only devices skip hover.
- Fit: HUDScale = viewportY / 760 clamped 0.55–1.25.
- Idle effects (we turned these OFF in our game, the user wants static buttons): spinning InnerStroke gradient (70°/s), spinning shines (25–35°/s), offer icon bob (4 px), rainbow faces.
- Clicks fire `ButtonClicked` BindableEvent (name, root).
- Cash counter: tweened count-up, +/- popup (green/red), tick sounds.

## How we use it (2026-12-16)
New project **ui** (~/Documents/UI/studio/ui.rbxlx). Copied from the Biome Map's live PlayerGui: Index, Shop, Daily (left), Animals (right, PlotTiers paw icon 114099722960111), and the topbar Settings / Backpack / Gift circles (BuilderIcons font: `gear`, `backpack`, `gift-box`). Static; only hover/press effects from this kit; clicks open nothing yet. Controller: StarterPlayerScripts.HUDButtons (~/Documents/UI/studio/HUDButtons.client.luau).

## Screens built on it
See [[UI Screens - Welcome Back, Daily & Gifts, Animals]] (Welcome Back, Daily & Gifts, Your Animals drawer, Actions menu, toasts and badges).
