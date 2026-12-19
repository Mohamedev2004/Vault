# UI Screens: Welcome Back, Daily & Gifts, Your Animals, Actions, Notifications

Built 2026-12-16 in the **ui** project (`~/Documents/UI/studio/ui.rbxlx`), copied from the user's reference videos:
- `~/Desktop/WelcomeBackmoney.mov`
- `~/Desktop/Daily&Gifts.mov`
- `~/Desktop/Animals.mov`

Reference crops are in `refs/ui/`. Button feel comes from [[UIverse Main HUD Kit]].

## Measuring rule
- The videos are 2816x1762 screen recordings. Every size is **reference px × 0.613** (1080 / 1762).
- The reference HUD side tiles come out at exactly our 134 px tiles, which confirms the factor.
- Everything is laid out in **design pixels at 1080 tall**. Each screen root has a UIScale of viewportY / 1080, so offsets equal the reference measurements.
- Font is **Fredoka One** in all three references (the Biome Map uses Montserrat Heavy). The Robux glyph `\u{E002}` renders in Fredoka.

## Code layout (sources on disk, pushed into Studio)
Sources live in `~/Documents/UI/studio/src/`, laid out like Rojo. To push them, run the local server (recv.py on 127.0.0.1:8765), then in Studio use `HttpService:GetAsync` and set `.Source`.

| Path | What |
|---|---|
| ReplicatedStorage/UI/Theme | Colours, skins (candy surfaces), fonts, images, sounds, rarity/mutation/size colours |
| UI/Util | Instance helpers, outlined text, emoji, money format, away/clock time |
| UI/Sound | Audio API chain AudioPlayer → AudioFader "SFX" → AudioDeviceOutput |
| UI/Surface | `paint` (lip, gradient face, studs, 2 diagonal stripes, ring), `button`, `closeButton`, `interact` (1.08 hover / 0.92 press, no hover on touch) |
| UI/Chrome | Window body with candy header band, separator, outline, lip |
| UI/Windows | Window manager: one main window at a time; popups stack; pop or drawer motion; `changed` signal; gamepad B closes (InputContext / InputAction / InputBinding) |
| UI/Notify | Toasts and badges (below) |
| UI/Celebrate | "DAY N CLAIMED!" title, cash burst, confetti, floating hints |
| UI/Net | Client side of the remotes: `request(action, ...)` toasts the reply and publishes state |
| UI/Screens/WelcomeBack, Daily, Animals | The screens |
| Shared/RewardsConfig | Days, gift tiers, products (Id 0 = not set up), animals (images from Biome IndexData), multipliers |
| Shared/Format | `short` / `money` (K … Nod), shared by server and client |
| ServerScriptService/UIServer | RemoteFunction `UIRemotes.Request` (validated, 12 calls/s limit), RemoteEvent `Push`, ProcessReceipt |
| Services/PlayerData | DataStore `UIPlayerData_v1`, key `Player_<UserId>`, 3 retries; defaults if unreachable (then never saves); autosave 2 min, BindToClose |
| Services/RewardsService | Welcome Back (offline income, 2 min..24 h), Daily (20 h cooldown, 48 h breaks the streak), Gifts (3 timers, daily refill), dev actions |
| Services/AnimalsService | Plot/backpack view, income, pickUp / equip / lock / sell / placeBest with toast replies |
| StarterPlayerScripts/UIClient | Builds the HUD from UITemplates, wires buttons, Actions menu, badges, menu slide-away, preloads art |

**The server decides everything.** The client only draws the state it is sent and shows the reply's toast.

## Actions button (top bar, right after Settings)
- A copy of the Settings button with the BuilderIcons glyph `lightning-bolt`. Backpack and Gift moved one slot right, using the same Biome TopbarInset rules.
- The dropdown is dark 18,18,21 in Builder Sans. Each item has a title and a one-line description.
  - Welcome Back
  - Daily ready
  - Gifts ready
  - Reset Daily & Gifts
  - Test toasts
  - Reset all data
- The server obeys dev actions only in Studio or for the place creator (`Rewards.devAllowed`).
- Clicking outside closes the menu (uses `PlayerGui:GetGuiObjectsAtPosition`).

## Notification system
- **Toasts:** candy pills stacked at top centre, kept below the top bar, max 4, about 3 s each, then fade (CanvasGroup).
  - Kinds: `info` (blue, star image), `success` (green, check), `error` (red, warning).
  - Repeating the same message refreshes it with a small bump instead of stacking a copy.
  - Always at screen centre, even with the Animals drawer open (user's rule, 2026-12-16).
- **Badges:** keyed (`Notify.setBadge(key, "!" | count | nil)`, `bindBadge`, `badgeOn`).
  - `daily` drives the Daily side tile's AttentionFlag and the DAILY tab.
  - `gifts` drives the Gift top-bar badge and the GIFTS tab.
  - The Daily screen recomputes both every second from server times.
  - `badgeOn` badges are built like the HUD tiles' AttentionFlag: 44 px red disc, 4 px white ring, Montserrat Heavy "!" at 34, nudged 2 px down. The DAILY and GIFTS tabs use them (44), and so does the top-bar Gift button (26, it replaced the Biome template badge).
  - The badge stroke must use `ApplyStrokeMode = Border`. On a TextLabel the default stroke outlines the "!" and turns it into a white blob.

## Welcome Back (875x651, header 124, magenta)
- Gold bars icon 82515191104943 hangs over the top-left corner.
- Title "Welcome Back!" 80. Subtitle 37 (lavender).
- Faint money box with the cash stack on the left and a green gradient amount at 108.
- "Away for 18h 28m".
- Buttons: CLAIM (green) and `2X ⏣ 19` (orange), both 377x110.
- No X. A claim closes it.
- It opens by itself whenever the server state has `welcome`.

## Daily & Gifts (1135x682, header 106, sky blue)
- **Cards:**
  - Header tabs: DAILY at x 633 (w 190), GIFTS at x 829 (w 174), X centred at 1077. They were moved 24 px left so the GIFTS badge isn't cut by the X.
  - Columns at x 18 / 290 / 562, card 258x254. Rows at y 128 / 398.
  - The Day 7 card is 284x528 at x 834.
  - Skins: blue for days 1–3, purple for 4–5, yellow for 6, rainbow for 7.
- **Card states:**
  - CLAIM! (green, rainbow ring and pink TODAY! ribbon).
  - Countdown (blue with clock, slate NEXT ribbon).
  - LOCKED (red with padlock).
  - CLAIMED (grey, dimmed card, green tick).
- **Clicking a card that can't be claimed** floats red text: "LOG IN EVERY DAY TO REACH DAY N!" or "NEXT REWARD IN …".
- **Below the window:** UNLOCK ALL `⏣ 90` (gold, 417x66) and DETAILS (blue). DETAILS opens the green "UNLOCK ALL" popup (668x600) with a scrolling explanation and GOT IT!.
- **Icons** (sizes measured on the 13.57.58 recording): small-card art 104 px centred 100 px down, animal box 114, gift 158.
- **Animations** (`UI/Pop`, from Screen Recording 2026-12-16 at 13.57.58):
  - Window open: the window pops 0.6 → 1 (Back 0.32 s); then the cards pop in from 0, one after another (Day 1 → Day 7, 0.05 s apart, Back 0.3 s), then the TODAY!/NEXT ribbon.
  - Tab switch: header icon spins in from small (−40° → rest, Back 0.35 s), title pops from 0.5; the cards pop in left to right 0.067 s apart.
  - Hover: card grows to 1.06 (Quad 0.12 s) and rises above its neighbours; one card at a time per group; none on touch.
- **Claim** (`Celebrate.claim(title, line, image, card)`, timed on Daily&Gifts.mov):
  1. 0–0.6 s: 12 small reward stacks (66 px) spray up out of the claimed card and fall, with a bit of confetti.
  2. 0.55 s: screen dims (navy, 0.45). Reward icon 264 px on turning rays (y 285), "DAY N CLAIMED!" 104 px light-blue gradient with navy stroke (y 489), amount 34 px white (y 592), confetti falling over it.
  3. About 1.75 s later it all fades out together (0.3 s).
- **GIFTS tab:**
  - Three cards 349x518: EVERY 5 / 15 / 60 MIN, "N / N LEFT TODAY", pips, odds rows (dark pills with a yellow %), timer button.
  - The timer button turns green **OPEN!** when ready and grey DONE when used up.
  - The 60-min card has 4 odds rows, so its rows are tighter (27 px).

## Your Animals drawer (533x864, right side, header 80 magenta)
- Slides in from the right edge (Back 0.42 s). Both side menus, including the Animals tile, slide away.
- Header: paw icon overflowing, title scaled to fit, gold-stroked pill "20/20", red X.
- Sections: "ON YOUR PLOT 20/20" and "BACKPACK N" (counts in green).
- **Rows** (481x147, dark with a white 4 px edge):
  - Tile 124 with a tag-coloured gradient.
  - Tag pill: SPECIAL (purple), LIMITED (red), "1 in N" (dark), BOUGHT (purple).
  - Text: mutation (GOLD / DIAMOND / RAINBOW), name in its rarity colour, size word in its colour, green rate "/s".
- **Row buttons:**
  - PICK UP (blue) on the plot; EQUIP (green) in the backpack.
  - Round lock button: grey with an open lock, or gold with a closed lock.
  - SELL: red, or grey when locked. Tap twice: the first tap shows "SURE?" for 3 s.
- PLACE BEST: gold, 478x89.
- Rows are reused by animal id, so a redraw never resets a hover.
- Toast texts are word-for-word from the video: "Unlocked! It can be sold again.", "Locked! SELL and SELL ALL skip it now.", "Your best 20 animals are already on your plot!"

## Known gaps / next
- **Gift, clover and star** were cut from the reference recording (they're in no place we have: Biome Map, game-ui, Free UI kit, HUD kit, inventory). Uploaded 2026-12-16:
  - Theme.Images.GiftGreen 75493846412232
  - Clover 117549462559204
  - Star 109997647186158

  Source PNGs are in ~/Documents/UI/studio/art/. They are about 180–280 px, so swap in the original art if a teammate has it.
- The new recording's HUD differs from ours (a "Gift" tile with a rainbow border replacing Daily on the left, a calendar button in the top bar). Not copied yet.
- Products UnlockAll and WelcomeDouble have Id 0. In Studio they are simulated ("Studio test purchase"); live servers say "not set up yet". Create real dev products before shipping.
- Index, Shop and Backpack still open nothing.
- Images load late on the very first open; UIClient now preloads them with `ContentProvider:PreloadAsync` on ImageLabels. Decals cause "No asset content representation" warnings.

## Idle motion & sounds (2026-12-16)

### Idle motion (measured on the 13.57.58 recording, runs only while the window is open, RenderStepped)
- Every reward item (Daily cards 1-6 and the three gift icons) bobs ±3.5 design px on a 3.3 s sine, with no rotation; each card has its own phase.
- Day 7 (Rainbow Toad):
  - The box rocks ±4° on a 2.4 s cycle and bobs at 70%.
  - A rainbow UIGradient sweeps across the toad image (3 s loop, saturation 0.45).
  - Faint black rays (Glow image) turn behind the toad at 14°/s, clipped by the box.
  - 4-point sparkles (gold, white, pink, cyan) twinkle at random spots every 0.18–0.33 s, live ~0.9 s.
  - The card's rainbow face cycles its hues and swings its angle.
  - The sunburst turns at 10°/s.
  - The FREE! ribbon wobbles ±4°.
  - The "RAINBOW TOAD" text gradient flows.
- Code: the idle block in Screens/Daily.

### Sounds (Creator Store, all verified to load and play)
The reference recordings have no audio track, so each sound was matched by category.

| Key | Asset | Used for |
|---|---|---|
| Cash | 1319346243 (cash register) | cash claims, Welcome Back claim / 2x |
| Coins | 133570405319995 (coin clink) | follows Cash by 0.12 s |
| Claim | 71491555548135 (glow-up chime) | the big "CLAIMED!" overlay |
| Gift | 4612374036 (bling) | gift opened, non-cash daily rewards |
| Notify | 114054651407074 (positive synth) | info toast |
| Success | 105594098084240 (collect chime) | success toast |
| Error | 87519554692663 (negative blip) | error toast |

- Hover, Press, Open and Close keep the UIverse kit sounds.
- Celebrate.claim(title, sub, image, from, sound) takes "Cash" or "Gift".

## Round 3: 22.02.48 recording (with sound), wallet, Day 7 wiggle (2026-12-16)

### Recordings
- 21.53.21.mov and the four earlier recordings have no audio track (the Mac screen recorder doesn't capture game sound).
- 22.02.48.mov does have audio.
- The reference game belongs to a friend, so it can't be opened. Everything comes from the video.

### Sound matching
- Method: each sound in the recording is cut out at its onset and turned into 24 log-spaced bands × 60 frames/s.
- Each Creator Store candidate is measured the same way in Studio: AudioPlayer → AudioAnalyzer:GetSpectrum in Edit mode, with results posted to a local receiver.
- Calibration: repeats of the same recorded sound score 0.86–0.94; different sounds score about 0.6.

| Event | Asset | Score | Notes |
|---|---|---|---|
| Gift OPEN / claim | 133570405319995 (Coin Clinking) | 0.87 | real match |
| Button click | 113397864512278 | 0.83 | close |
| Window close | 103752760689781 | 0.83 | close |
| Hover, window open, toasts | none | below 0.7 | kept the previous sounds; probably not public Store assets |

### Day 7 motion
- Slow tilt ±4° on a 4.2 s cycle.
- Every 2.8 s a damped wiggle: 13°·e^(−t/0.22)·sin(2π·9.5·t), lasting 0.7 s.

### Wallet (UI/Wallet)
- Bottom-left cash icon, 64 px centred at (50, 993).
- Text from x 91, size 43, light-green gradient (135,232,98)→(95,199,72), outline (4,22,4).
- Own ScreenGui, DisplayOrder 5, so the claim dim covers it like in the reference.
- Counts to the new balance over 1.1 s (Quad InOut).

### Cash flight (Celebrate.flyToWallet)
- Stacks spray out of the card for 0.3 s.
- They then stream into the wallet icon one every 0.07 s, each on a 0.5 s Quad In bezier, shrinking from 66 to 44 px.
- The icon pops to 1.18 on each hit.
- The claimed card flashes white.
- Used by Daily cash claims, Gift cash and Welcome Back (claim and 2x).
- A gift claim now returns extra {kind, species, line}; the overlay shows "+$X" or the animal name with the right art.

### Not done yet
- "NEW BOW UNLOCKED!" and "NEW GEAR!" upgrade notifications (seen in 21.53.21).
- Power, lucky-shot and friend-boost rows of the stats block.

### Fixes (2026-12-16)
- **Close button:** plays one sound, the window's close sound. The button click is skipped through the NoPressSound attribute set by Surface.closeButton. In the reference the X makes only the close sound.
- **Animals lock:** always the closed gold padlock (LockClosed).
  - Locked: gold button, padlock at full colour.
  - Not locked: grey button, padlock at ImageTransparency 0.4 tinted (175,175,175).
  - Matches the 22.02.48 Your Animals and Sell rows. LockOpen is no longer used.
- **Card hover sound:** Pop.hover plays Hover once when the pointer enters a Daily or Gift card. The buttons inside the card are tagged NoHoverSound, so they stay silent on hover.
- **Close sound reverted** at the user's request to the original 138409154614452 (volume 0.45, speed 0.9). The X still plays only one sound.
- **Animals rows re-measured** from 22.02.48:
  - White border 5.5 px.
  - PICK UP 129×54.
  - SELL 89×50, right-aligned 14 px inside the border.
  - Lock 43×53 under PICK UP's left edge.
  - Row 150 px tall with a 2 px gap.

### Upgrade notifications (UI/Unlock), 2026-12-16
- Two cards: "NEW BOW UNLOCKED!" (magenta header) and "NEW GEAR!" (blue header).
  - Measured from the only frames left of 21.53.21: 1 fps, 704 px wide. The original temp recording is gone.
  - Card 630×248, centred at the top, placed at the top of the toast stack (`Notify.stack()`), so toasts line up under it.
  - Header 64 px tall. Red X square 50×44.
  - Rarity tile 152 px with the item model turning in a ViewportFrame (the bow is held diagonally and rocks ±18°).
  - Text: NOW YOU CAN BUY (23 px), name (42 px; pink gradient for bows, white for gear), price (32 px).
  - Gear only: dark pill with the price and "+XP / rep".
  - Green SHOP / UPGRADE button 165×55.
  - Gold countdown bar runs out in 7 s and pauses while the pointer is on the card.
- Pops in with Back 0.35 s and leaves by shrinking and fading over 0.22 s.
- Sound `Unlock` = 77941314495631 ("unlock-new-item-game-notif"). The reference clip has no audio, so this was picked by ear.
- Triggered from Actions: "New bow unlocked" and "New gear".
- Models in ReplicatedStorage.UIModels:
  - Bow 82137658715480: stripped to meshes, recoloured purple, limb thickened. Placeholder.
  - Bench 87156422618458: stripped to meshes.

## Shop & Index (2026-12-16, reference 23.14.30.mov)
- **Shop** (UI/Screens/Shop): Featured eggs (Fairytale, Candy), Server Luck, Cash, Slash Power, Lucky Shots, Gamepasses (2x Money, 2x Meditation XP), Animals deals, Free Gift. Catalogue in RewardsConfig `Config.Shop`; every item is a product (Id 0 = simulated in Studio). Server: ShopService.grant / claimFree. Art cut from the recording, ids in `art/shop/asset_ids.txt`.
- **Index** (UI/Screens/Index): "Animal Collection", 20 zones x 8. Data copied read-only from the Biome Map's `ReplicatedStorage.IndexData` into `Shared/IndexCatalog`: island picture per zone (the "map blocks", already uploaded by the team), picture + white silhouette per animal. Each zone's rarest animal is its legend row with real odds. Found species are saved in `data.found`.
- The Biome Map zone lists differ from the SlashForAnimals repo in zones 15-20; the Index follows the Biome Map.
- Top-bar gift badge shrunk to 18 px.
- Round 2 (2026-12-17): Index header + footer use the trigger's book image (rbxassetid://127560884456958). Cards use 3-stop rarity gradients (light / saturated / deep) with a soft glow behind each picture; zone columns are 3-stop zone-tint gradients with studs and a glow behind the island. Tooltip copied from the reference (7.5 s): dark 380x132 box, rarity-gradient pill with studs (name 36, rarity 26), "Catch in <zone>" in lavender; it sits beside the pointer and flips left near the screen edge.
- Round 3 (2026-12-17): PERMANENT / LIMITED tabs removed. MISSING ONLY (charcoal skin, gold when on) and MY WORLD (green) are now Surface candy buttons. 9 animals per zone: the 8 Biome Map animals as cards (two full rows of 4) + a new Secret legend each (UI place only): Harvest Titan, Elder Treant, Savanna Colossus, Glacier Behemoth, Coral Leviathan, Magma Titan, Pharaoh Scarab, Jade Serpent King, Swamp Hydra, Avalanche Titan, Crystal Colossus, Lich King, Sphinx Lord, Abyssal Queen, Tempest Roc, Void Wraith, Primordial Dragon, Seraph Lion, Storm Sovereign, Cosmic Phoenix. No art yet, so they show a black "?" (add picture/silhouette ids in IndexCatalog `legends` when art exists). Total 180.
- Round 4 (2026-12-17): footer bar fill is plain green (white diagonal stripes removed). Test players start with 70/180 found (PlayerData START_FOUND: the owned animals + the next species in zone order).
- Shop polish (2026-12-17): section pills lighter slate (gradient over white), buy/CLAIM buttons use new Theme skin `lime`, cards get a dark tint of their colour as border + soft white inner rim, stronger rays, twinkling four-point sparkles (uploaded sparkle_gold 80625350375024 / sparkle_white 95675736651884) on egg cards, Server Luck, Super/Max Value cards and Free Gift.
- Header consistency (2026-12-17): Index and Shop follow the Daily header spec: header 106, icon tilted -10 hanging off the top-left (calendar 142; the wide book art 168 and Shop basket 98532188147612 at 158, to look the same size), title x147 size 72, close 76 at y52. Shop window height 766 to keep its list height.
- Opening motion (2026-12-17): Index and Shop open like Daily & Gifts (Pop helpers). Header icon spins in from -50 to -10 while growing from 0.3, the title pops from 0.5, then buttons and parts pop in order. Index order: toggles, then for the first 2 visible zones the column, cards and legend row (0.04 s apart), then the footer bar and book. Shop order: GIFT!, the first 4 list items (Featured pill, both egg cards, Server Luck pill), the 6 odds slots of the first egg, then its 3 Buy buttons. Zone cards no longer show the n/9 count.

## Sword Shop & Sell stalls (2026-12-17)
- Restyled in the UI place (workspace.Stalls, built by ~/Documents/UI/studio/build/Stalls.luau; re-run it to rebuild). Biome Map untouched (read only).
- Reference style (Bow Shop / Sell / Traveling Merchant): framed sign board + pixel icon tile (sword / coin), 9-stripe scalloped awning, cream pillars with coloured bands and lanterns, pixel-diamond counter, goods on shelves, crates/barrels. Sword Shop green, Sell red (the Biome sign colours).
- Shopkeepers are the team's own Biome models (Zoro in SwordShop, Gintoki in Sell), copied exactly via SerializationService into ServerStorage.BiomeStallImports, standing outside on the walkway side, turned toward players.
- Kept from the Biome Map: the white dashed floor zone (Zone part + 13 Dash parts) in front of each stall.
- StarterPlayerScripts/Shopkeepers (src/StarterPlayerScripts/Shopkeepers.client.luau): breathing bob, right-arm wave (bone "Right Arm_03", X raises, Z wags) when you come within 42 studs, a pop-in greeting bubble ("Need a new blade?" / "Sell your animals here!") anchored above the head, bobbing icon tiles.

### Stalls round 2 (2026-12-17)
- Our katanas everywhere: ReplicatedStorage.Shared.KatanaData (generated by build/gen_katana_data.py from ~/Documents/Katana/Katanas_Batch1-5.blend: blade curve, hamon line, fitting sizes and colours) + KatanaModel.build(name, length, bold) → part-built katana. Stand-in until the meshes are uploaded (art/katana is not an approved upload folder yet).
- Sword Shop: 6 katanas on two wall racks (Rookie Blade, Thunder Draw, Frost Whisper / Cloud Drift, Cursed Moonlight, Ice Dragon Fang) + Flame Emperor Blade featured on the counter. Shields and old swords removed.
- Sword Shop zone: dashes neon green rgb(30,235,90) + translucent neon fill inside.
- Zoro: static (attribute Static), Santoryu pose — Moon Fang right hand, Venom Thread left hand, Ivory Road in his teeth. Arm bones turned only ~20° (the skinned blocky arm shears past ~25°).
- Gintoki's wave: arm lifts out to the side (around the forward axis) with a smooth lift/hold/drop and a side-to-side sweep, instead of swinging forward.
- Katana meshes uploaded: asset 79784865537461 (art/katana/Katanas_All.glb). Library: ReplicatedStorage.KatanaMeshes, one Model per sword (display names), colours restored from the Blender materials (importer drops them; blade = Blade/Blade2/3/4 = Ji/Shinogi/Hamon/EdgeLine), pivot = grip centre, tip +Y, edge -X. KatanaModel.build now clones these (ScaleTo + optional bold); the part-built version is only a fallback.
- UI place is now a cloud place (placeId 72834433099055); its HTTP allowlist blocks the local file server, so code is pushed inline.
