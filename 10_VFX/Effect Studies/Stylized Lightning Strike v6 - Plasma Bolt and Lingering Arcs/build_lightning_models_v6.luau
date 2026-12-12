-- Stylized Lightning Strike v6 "Plasma Bolt and Lingering Arcs": five one-shot ground strikes in the owner's blue (50, 142, 255).
-- Changes from v5 (owner's notes of 2026-11-11):
--   * the plasma sheet "Lightning30" is the main bolt; the thin bolt sheet 9178507829 is gone
--   * the bold Beam115 bolt stays, but mostly transparent, behind the plasma
--   * impact flash "Impact13", glow "Glow 2", "lens flare" and "rainbow flare": half transparent, tinted like the bolt
--   * more and smaller Star113 glints
--   * no thrown arcs, sparks or debris: only "Bezier Lightning" and "Light Grey Lightning", which keep arcing over
--     the hit point for about 1 s after the strike
--   * "Ground30" broken ground, half transparent, fading out
--   * dust: more transparent, flatter, and it no longer rises
-- Run in Studio Edit mode (command bar or MCP execute_luau).
-- WARNING: re-running DESTROYS Workspace.StylizedLightningStrikes_v6 and rebuilds it (Script children are kept).
-- Every emitter is burst-only (Enabled false, Rate 0 unless EmitDuration > 0) and carries the VFX Forge timing
-- attributes EmitCount / EmitDelay / EmitDuration. Nothing here touches Lighting, EmitModule or the plugin.

local CHS = game:GetService("ChangeHistoryService")

local FOLDER_NAME = "StylizedLightningStrikes_v6"
local ORIGIN = Vector3.new(-40, 0, -64) -- first model; ground is the Baseplate top (y = 0)
local SPACING = 20

local TEX = {
	-- sent for v6 (names are the plugin's card titles)
	lightning30 = { id = "17005865240", grid = "4x4" }, -- "Lightning30": plasma that flares up and collapses; frame 13 is empty, 14-16 are wisps
	impact13 = { id = "16892226410" }, -- "Impact13": spiky star burst with a hollow centre
	lensFlare = { id = "134484695262597" }, -- "lens flare": horizontal anamorphic streak with rainbow fringes
	rainbowFlare = { id = "109806158272032" }, -- "rainbow flare": thin rainbow halo ring
	glow2 = { id = "6673021984" }, -- "Glow 2": soft glow with a wide halo (600 px)
	bezier = { id = "14367526987", grid = "4x4" }, -- "Bezier Lightning": one tiny curved arc per frame, at a different place each frame
	greyArcs = { id = "89116956652289", grid = "4x4" }, -- "Light Grey Lightning": 13 frames, a zigzag arc that grows and breaks up
	ground30 = { id = "78777197785281" }, -- "Ground30": cracked crater seen from above
	-- kept from v5
	beam = { id = "79859337113979" }, -- "Beam115": one bold soft zigzag bolt, top edge to bottom edge
	star4 = { id = "14590086212" }, -- "Star113": four-point star with long hair-thin rays
	impact = { id = "82589360934651" }, -- radial burst of rays with a hollow centre
	dust = { id = "13388193136" }, -- "dust": one soft cloud (Smoke and Clouds)
	dustKick = { id = "13556798897" }, -- "dust (1)": a second soft cloud
	glow = { id = "75621905123096" }, -- soft glow dot (512 px)
	shockRing = { id = "18707464177", grid = "4x4" }, -- electric ring, only the first 6 of 16 frames are drawn
}

local WHITE = Color3.fromRGB(255, 255, 255)
local PALE = Color3.fromRGB(196, 224, 255)
local MAIN = Color3.fromRGB(50, 142, 255) -- the owner's colour
local DEEP = Color3.fromRGB(20, 72, 220)
-- flare tint: MAIN lifted a little, so a trace of the rainbow survives the multiply
local FLARE = Color3.fromRGB(90, 160, 255)
-- dust tint: the dust textures are mid grey, so the tint has to be almost white to read as light neutral dust
local DUST_A = Color3.fromRGB(232, 230, 226)
local DUST_B = Color3.fromRGB(196, 195, 193)
local DUST_BRIGHT = 1.25
local GROUND_TINT = Color3.fromRGB(226, 230, 240)

local GRID = { ["2x2"] = Enum.ParticleFlipbookLayout.Grid2x2, ["4x4"] = Enum.ParticleFlipbookLayout.Grid4x4,
	["8x8"] = Enum.ParticleFlipbookLayout.Grid8x8 }
local FACE_UP = Enum.ParticleOrientation.FacingCameraWorldUp
local FACE = Enum.ParticleOrientation.FacingCamera
local FLAT = Enum.ParticleOrientation.VelocityPerpendicular -- with Speed 0.01 the quad lies on the floor
-- for emitters on a sideways attachment: X = 180 turns the emission axis all the way round the vertical,
-- Y is the tilt above and below the ground plane
local RADIAL = Vector2.new(180, 6)

local function ns(points)
	local kp = {}
	for _, p in points do table.insert(kp, NumberSequenceKeypoint.new(p[1], p[2], p[3] or 0)) end
	return NumberSequence.new(kp)
end
local function cs(...)
	local list = { ... }
	if #list == 1 then return ColorSequence.new(list[1]) end
	local kp = {}
	for i, c in list do table.insert(kp, ColorSequenceKeypoint.new((i - 1) / (#list - 1), c)) end
	return ColorSequence.new(kp)
end
local function nr(a, b) return NumberRange.new(a, b or a) end

-- p: Tex, Flip ("OneShot" default | "Random" = one random still frame | "Flicker" = random start, 24 fps),
--    Count, Delay, Duration + any ParticleEmitter property. overrides: same keys, applied last.
local SPECIAL = { Tex = true, Flip = true, Count = true, Delay = true, Duration = true }
local function emitter(parent, name, p, overrides)
	local e = Instance.new("ParticleEmitter")
	e.Name = name
	e.Enabled = false
	e.Rate = 0
	e.LightInfluence = 0
	e.LightEmission = 1
	e.Speed = nr(0)
	e.SpreadAngle = Vector2.zero
	e.Texture = "rbxassetid://" .. p.Tex.id
	if p.Tex.grid then
		e.FlipbookLayout = GRID[p.Tex.grid]
		local flip = p.Flip or "OneShot"
		if flip == "OneShot" then
			e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
		else
			e.FlipbookMode = Enum.ParticleFlipbookMode.Loop
			e.FlipbookStartRandom = true
			e.FlipbookFramerate = nr(flip == "Flicker" and 24 or 0)
		end
	end
	for k, v in p do
		if not SPECIAL[k] then e[k] = v end
	end
	local count, delay, duration = p.Count or 1, p.Delay or 0, p.Duration or 0
	for k, v in overrides or {} do
		if k == "Count" then count = v elseif k == "Delay" then delay = v elseif k == "Duration" then duration = v
		else e[k] = v end
	end
	e:SetAttribute("EmitCount", count)
	e:SetAttribute("EmitDelay", delay)
	e:SetAttribute("EmitDuration", duration)
	e.Parent = parent
	return e
end

-- ───────── layer recipes. at(name, height, sideways) returns the model's attachment (created on first use).
-- gain scales the additive flash layers: the more of them a model stacks, the lower it has to be (Bloom).
-- Hue rule (measured in v5): an additive layer tinted MAIN keeps the owner's blue only while Brightness stays
-- between about 1.2 and 1.9, so the ramps run PALE / MAIN / DEEP and white is only ever the first keypoint. ─────────
local K = {}

-- MAIN BOLT: the plasma sheet, played once. The drawing fills roughly the middle 60% of each cell, so the quad is
-- made taller than wide with Squash (positive = narrower and taller) and centred a little above h / 2.
function K.plasmaBolt(at, l, gain)
	local h = l.h or 16
	emitter(at(l.att or "Bolt", h * 0.56), l.name or "PlasmaBolt", {
		Tex = TEX.lightning30, Delay = l.delay or 0,
		Size = ns({ { 0, h * 0.8 }, { 0.15, h }, { 1, h } }),
		Squash = NumberSequence.new(0.3),
		Transparency = l.ghost and ns({ { 0, 0.35 }, { 0.6, 0.5 }, { 1, 1 } })
			or ns({ { 0, 0 }, { 0.55, 0.08 }, { 0.8, 0.35 }, { 1, 1 } }),
		Lifetime = nr(l.life or 0.45),
		Color = ColorSequence.new({ ColorSequenceKeypoint.new(0, PALE), ColorSequenceKeypoint.new(0.15, MAIN),
			ColorSequenceKeypoint.new(0.7, MAIN), ColorSequenceKeypoint.new(1, DEEP) }),
		LightEmission = 0.5, -- at 0.7 and Brightness 1.5 the plasma read pale grey, not blue
		Brightness = (l.b or 1.15), ZOffset = 1.5, Orientation = FACE_UP,
	}, l.set)
end

-- bold zigzag bolt (Beam115), now a translucent streak behind the plasma.
-- Beam115 is a Beam texture: Size h / 1.85 with Squash 0.65 makes the quad narrow and about h tall.
function K.beamBolt(at, l, gain)
	local h = l.h or 16
	emitter(at(l.att or "BeamBolt", h * 0.5), l.name or "BeamBolt", {
		Tex = TEX.beam, Delay = l.delay or 0,
		Size = NumberSequence.new(h / 1.85),
		Squash = NumberSequence.new(0.65),
		Transparency = l.ghost and ns({ { 0, 0.7 }, { 0.5, 0.82 }, { 1, 1 } })
			or ns({ { 0, 0.45 }, { 0.3, 0.45 }, { 0.42, 0.8 }, { 0.55, 0.5 }, { 0.8, 0.74 }, { 1, 1 } }),
		Lifetime = nr(l.life or 0.26),
		Rotation = nr(l.rot or 0),
		Color = cs(PALE, MAIN, MAIN, DEEP),
		LightEmission = 0.6,
		Brightness = l.b or 1.2, ZOffset = 0.6, Orientation = FACE_UP,
	}, l.set)
end

-- soft column of light behind the bolt (the glow dot stretched tall)
function K.boltGlow(at, l, gain)
	local h = l.h or 16
	emitter(at("BoltGlow", h * 0.6), "BoltGlow", {
		Tex = TEX.glow,
		Size = ns({ { 0, h * 0.8 }, { 1, h * 0.8 } }),
		Squash = NumberSequence.new(0.8),
		Transparency = ns({ { 0, 0.45 }, { 0.5, 0.62 }, { 1, 1 } }),
		Lifetime = nr(0.34),
		Color = cs(MAIN, DEEP),
		Brightness = 0.9 * gain, ZOffset = 0.3, Orientation = FACE_UP,
	}, l.set)
end

-- "Impact13": one very short spiky flash at the hit point (the tutorial holds it for 0.05 s; 0.12 s reads better here).
-- At size 18 and Brightness 1.8 it was a burnt-white star that hid the bolt.
function K.impact13(at, l, gain)
	local s = l.s or 14
	emitter(at("Flash", 2.5), "Impact", {
		Tex = TEX.impact13, Delay = 0.03,
		Size = ns({ { 0, s * 0.5 }, { 0.4, s }, { 1, s * 1.1 } }),
		Transparency = ns({ { 0, 0 }, { 0.5, 0.15 }, { 1, 1 } }),
		Lifetime = nr(l.life or 0.12),
		Rotation = nr(0, 360),
		Color = cs(PALE, MAIN),
		Brightness = (l.b or 1.3) * gain, ZOffset = 4,
	}, l.set)
end

-- "Glow 2": constant size, fades in and out, same blue as the bolt
function K.glow2(at, l, gain)
	local s = l.s or 30
	emitter(at("Flash", 2.5), "Glow", {
		Tex = TEX.glow2, Delay = 0.02,
		Size = NumberSequence.new(s),
		Transparency = ns({ { 0, 1 }, { 0.06, 0.15 }, { 0.5, 0.45 }, { 1, 1 } }),
		Lifetime = nr(0.9),
		Color = cs(MAIN, MAIN, DEEP),
		Brightness = (l.b or 2.4) * gain, ZOffset = 3,
	}, l.set)
end

-- "rainbow flare": the halo ring, half transparent and tinted, so the rainbow is only a hint.
-- Both flare textures are faint and the blue tint removes most of their light: they need Brightness 4-5 to show at all.
function K.rainbowFlare(at, l, gain)
	local s = l.s or 22
	emitter(at("Flash", 2.5), "RainbowFlare", {
		Tex = TEX.rainbowFlare, Delay = 0.04,
		Size = ns({ { 0, s * 0.7 }, { 1, s } }),
		Transparency = ns({ { 0, 1 }, { 0.08, 0.25 }, { 0.5, 0.5 }, { 1, 1 } }),
		Lifetime = nr(0.9),
		Color = cs(FLARE, MAIN),
		Brightness = (l.b or 4.2) * gain, ZOffset = 5,
	}, l.set)
end

-- "lens flare": the horizontal streak, half transparent and tinted
function K.lensFlare(at, l, gain)
	local s = l.s or 24
	emitter(at("Flash", 2.5), "LensFlare", {
		Tex = TEX.lensFlare, Delay = 0.04,
		Size = ns({ { 0, s * 0.6 }, { 0.15, s }, { 1, s * 0.8 } }),
		Transparency = ns({ { 0, 1 }, { 0.08, 0.15 }, { 0.5, 0.45 }, { 1, 1 } }),
		Lifetime = nr(0.7),
		Color = cs(FLARE, MAIN),
		Brightness = (l.b or 5) * gain, ZOffset = 6,
	}, l.set)
end

-- four-point star (Star113) over the flash, kept small. rot = 45 gives the diagonal cross.
function K.star4(at, l, gain)
	local s = l.s or 16
	emitter(at("Flash", 2.5), l.name or "Star", {
		Tex = TEX.star4, Delay = l.delay or 0.04,
		Size = ns({ { 0, s * 0.3 }, { 0.15, s }, { 1, s * 0.55 } }),
		Transparency = ns({ { 0, 0.15 }, { 0.35, 0.35 }, { 1, 1 } }),
		Lifetime = nr(l.life or 0.28),
		Rotation = nr(l.rot or 0),
		Color = cs(WHITE, MAIN, MAIN),
		Brightness = (l.b or 1.6) * gain, ZOffset = 4.2,
	}, l.set)
end

-- many small four-point stars thrown outward that twinkle twice before they go
function K.glints(at, l, gain)
	emitter(at("Burst", 0.6), l.name or "Glints", {
		Tex = TEX.star4, Count = l.count or 22, Delay = l.delay or 0.1,
		Speed = nr(14, 40), SpreadAngle = Vector2.new(80, 80), Drag = 3.5,
		Acceleration = Vector3.new(0, -6, 0),
		Size = ns({ { 0, 0 }, { 0.2, 1.5, 0.3 }, { 0.5, 0.7 }, { 0.75, 1.3, 0.3 }, { 1, 0 } }),
		Transparency = ns({ { 0, 0 }, { 0.5, 0.45 }, { 0.75, 0 }, { 1, 1 } }),
		Lifetime = nr(0.5, 0.95),
		Color = cs(WHITE, MAIN),
		Brightness = 2, ZOffset = 0.8,
	}, l.set)
end

-- LINGERING ARCS, the only electricity left after the strike. Both emit for `Duration` seconds from a sideways
-- attachment, so the arcs sit in a low ring round the hit point; each one plays its sheet once and is gone.
-- With Delay 0.15, Duration 0.55 and Lifetime up to 0.55 the last arc dies about 1.2 s after the strike.
function K.bezierArcs(at, l, gain)
	emitter(at("Arcs", 1.6, true), "BezierArcs", {
		Tex = TEX.bezier, Delay = 0.15, Duration = l.duration or 0.55, Count = 0,
		Rate = l.rate or 16,
		Speed = nr(10, 26), SpreadAngle = Vector2.new(180, 40), Drag = 6,
		Size = ns({ { 0, 9, 2 }, { 1, 9, 2 } }), -- the arc is tiny inside its cell
		Transparency = ns({ { 0, 0 }, { 0.8, 0.15 }, { 1, 1 } }),
		Lifetime = nr(0.35, 0.55),
		Rotation = nr(0, 360),
		Color = cs(PALE, MAIN),
		Brightness = 1.6, ZOffset = 2,
	}, l.set)
end

function K.greyArcs(at, l, gain)
	emitter(at("Arcs", 1.6, true), "GreyArcs", {
		Tex = TEX.greyArcs, Delay = 0.15, Duration = l.duration or 0.55, Count = 0,
		Rate = l.rate or 10,
		Speed = nr(10, 24), SpreadAngle = Vector2.new(180, 40), Drag = 6,
		Size = ns({ { 0, 5.5, 1.2 }, { 1, 5.5, 1.2 } }),
		Transparency = ns({ { 0, 0.1 }, { 0.8, 0.25 }, { 1, 1 } }),
		Lifetime = nr(0.35, 0.55),
		Rotation = nr(0, 360),
		Color = cs(PALE, MAIN),
		Brightness = 1.4, ZOffset = 1.8,
	}, l.set)
end

-- "Ground30": the broken ground, flat on the floor, alpha-blended and half transparent; it pops in and fades out
function K.crater(at, l, gain)
	local s = l.s or 15
	emitter(at("Ground", 0.12), l.name or "Crater", {
		Tex = TEX.ground30, Delay = l.delay or 0.06,
		Orientation = FLAT, Speed = nr(0.01),
		Size = ns({ { 0, s * 0.75 }, { 0.06, s }, { 1, s } }),
		Transparency = ns({ { 0, 1 }, { 0.04, l.t or 0.45 }, { 0.6, (l.t or 0.45) + 0.12 }, { 1, 1 } }),
		Lifetime = nr(l.life or 1.5),
		Rotation = nr(0, 360),
		Color = cs(GROUND_TINT),
		LightEmission = 0, Brightness = 1, ZOffset = l.z or 0.1,
	}, l.set)
end

-- radial ray burst with a hollow centre, flat on the ground
function K.impactRing(at, l, gain)
	local s = l.s or 24
	emitter(at("Ground", 0.12), "ImpactRing", {
		Tex = TEX.impact, Count = 2, Delay = 0.06,
		Orientation = FLAT, Speed = nr(0.01),
		Size = ns({ { 0, s * 0.3 }, { 0.35, s * 0.85 }, { 1, s } }),
		Transparency = ns({ { 0, 0.15 }, { 0.3, 0.3 }, { 0.7, 0.65 }, { 1, 1 } }),
		Lifetime = nr(0.42),
		Rotation = nr(0, 360),
		Color = cs(PALE, MAIN, DEEP),
		Brightness = l.b or 2.6, ZOffset = 0.2,
	}, l.set)
end

-- electric ring flipbook, flat on the ground. Only 6 of its 16 frames are drawn: visible for the first 37% of Lifetime.
function K.shockRing(at, l, gain)
	local s = l.s or 14
	emitter(at("Ground", 0.12), "ShockRing", {
		Tex = TEX.shockRing, Delay = 0.08,
		Orientation = FLAT, Speed = nr(0.01),
		Size = ns({ { 0, s * 0.6 }, { 0.4, s }, { 1, s } }),
		Transparency = ns({ { 0, 0.1 }, { 0.3, 0.3 }, { 1, 1 } }),
		Lifetime = nr(0.8),
		Rotation = nr(0, 360),
		Color = cs(PALE, MAIN),
		Brightness = 1.1, ZOffset = 0.25,
	}, l.set)
end

-- thin neutral dust rolling outward along the ground. No upward acceleration, a low attachment and a flattened quad
-- (negative Squash = wider and shorter; Rotation stays near 0 so the flattening stays horizontal).
function K.dust(at, l, gain)
	emitter(at("Dust", 1.3, true), "Dust", {
		Tex = TEX.dust, Count = l.count or 9, Delay = 0.1,
		Speed = nr(16, 28), SpreadAngle = RADIAL, Drag = 2.6,
		Size = ns({ { 0, 5 }, { 0.3, 9 }, { 1, 13 } }),
		Squash = NumberSequence.new(-0.3),
		Transparency = ns({ { 0, 1 }, { 0.08, 0.76 }, { 0.5, 0.86 }, { 1, 1 } }),
		Lifetime = nr(1.3, 1.9),
		Rotation = nr(-14, 14), RotSpeed = nr(-5, 5),
		Color = cs(DUST_A, DUST_B), Brightness = DUST_BRIGHT,
		LightEmission = 0, ZOffset = -0.5,
	}, l.set)
end

-- smaller dust kicked out fast and low in front of the cloud
function K.dustKick(at, l, gain)
	emitter(at("Dust", 1.3, true), "DustKick", {
		Tex = TEX.dustKick, Count = l.count or 7, Delay = 0.08,
		Speed = nr(28, 42), SpreadAngle = RADIAL, Drag = 4,
		Size = ns({ { 0, 3 }, { 1, 7 } }),
		Squash = NumberSequence.new(-0.2),
		Transparency = ns({ { 0, 1 }, { 0.1, 0.7 }, { 0.6, 0.82 }, { 1, 1 } }),
		Lifetime = nr(0.6, 1),
		Rotation = nr(-14, 14), RotSpeed = nr(-8, 8),
		Color = cs(DUST_A, DUST_B), Brightness = DUST_BRIGHT,
		LightEmission = 0, ZOffset = -0.3,
	}, l.set)
end

-- ───────── the five models. Every one has the whole list the owner asked for; each adds layers to the previous. ─────────
local MODELS = {
	-- 1: exactly the requested set
	{ name = "Q1_PlasmaStrike", gain = 1, layers = {
		{ kind = "beamBolt" },
		{ kind = "plasmaBolt" },
		{ kind = "impact13" },
		{ kind = "glow2" },
		{ kind = "rainbowFlare" },
		{ kind = "lensFlare" },
		{ kind = "glints" },
		{ kind = "bezierArcs" },
		{ kind = "greyArcs" },
		{ kind = "crater" },
		{ kind = "dust" },
	} },
	-- 2: + ray burst on the ground and a fast low kick of dust
	{ name = "Q2_RingImpact", gain = 0.95, layers = {
		{ kind = "beamBolt" },
		{ kind = "plasmaBolt" },
		{ kind = "impact13" },
		{ kind = "glow2" },
		{ kind = "rainbowFlare" },
		{ kind = "lensFlare" },
		{ kind = "impactRing" },
		{ kind = "glints" },
		{ kind = "bezierArcs" },
		{ kind = "greyArcs" },
		{ kind = "crater" },
		{ kind = "dust" },
		{ kind = "dustKick" },
	} },
	-- 3: + a second, smaller plasma strike 0.2 s later, a light column behind the bolt and a small star on the flash
	{ name = "Q3_DoubleStrike", gain = 0.9, layers = {
		{ kind = "beamBolt", h = 18 },
		{ kind = "plasmaBolt", h = 18 },
		{ kind = "plasmaBolt", name = "PlasmaRestrike", att = "Restrike", h = 12, delay = 0.2, life = 0.36, b = 1.1 },
		{ kind = "boltGlow", h = 18 },
		{ kind = "impact13" },
		{ kind = "glow2" },
		{ kind = "rainbowFlare" },
		{ kind = "lensFlare" },
		{ kind = "star4" },
		{ kind = "impactRing" },
		{ kind = "glints" },
		{ kind = "bezierArcs" },
		{ kind = "greyArcs" },
		{ kind = "crater" },
		{ kind = "dust" },
		{ kind = "dustKick" },
	} },
	-- 4: + a wider, fainter second layer of broken ground, the electric ring and a late second wave of stars
	{ name = "Q4_GroundBreak", gain = 0.85, layers = {
		{ kind = "beamBolt", h = 18 },
		{ kind = "plasmaBolt", h = 18 },
		{ kind = "boltGlow", h = 18 },
		{ kind = "impact13", s = 16 },
		{ kind = "glow2", s = 32 },
		{ kind = "rainbowFlare" },
		{ kind = "lensFlare" },
		{ kind = "star4" },
		{ kind = "impactRing", s = 26 },
		{ kind = "shockRing" },
		{ kind = "crater", s = 16 },
		{ kind = "crater", name = "CraterWide", s = 25, delay = 0.12, t = 0.65, life = 1.2, z = 0.05 },
		{ kind = "glints" },
		{ kind = "glints", name = "GlintsLate", count = 10, delay = 0.45 },
		{ kind = "bezierArcs" },
		{ kind = "greyArcs" },
		{ kind = "dust", count = 10 },
		{ kind = "dustKick" },
	} },
	-- 5: everything: taller bolt, plasma restrike, a faint Beam115 afterimage turned 180 degrees, star cross, denser arcs
	{ name = "Q5_Overload", gain = 0.75, layers = {
		{ kind = "beamBolt", h = 20 },
		{ kind = "beamBolt", name = "BeamGhost", att = "BeamGhost", h = 20, rot = 180, delay = 0.2, life = 0.3, ghost = true },
		{ kind = "plasmaBolt", h = 20 },
		{ kind = "plasmaBolt", name = "PlasmaRestrike", att = "Restrike", h = 13, delay = 0.2, life = 0.36, b = 1.1 },
		{ kind = "boltGlow", h = 20 },
		{ kind = "impact13", s = 16 },
		{ kind = "glow2", s = 34 },
		{ kind = "rainbowFlare", s = 24 },
		{ kind = "lensFlare", s = 26 },
		{ kind = "star4" },
		{ kind = "star4", name = "StarCross", rot = 45, s = 11, delay = 0.08, b = 1.3 },
		{ kind = "impactRing", s = 26 },
		{ kind = "shockRing" },
		{ kind = "crater", s = 16 },
		{ kind = "crater", name = "CraterWide", s = 25, delay = 0.12, t = 0.65, life = 1.2, z = 0.05 },
		{ kind = "glints", count = 26 },
		{ kind = "glints", name = "GlintsLate", count = 12, delay = 0.45 },
		{ kind = "bezierArcs", rate = 22 },
		{ kind = "greyArcs", rate = 14 },
		{ kind = "dust", count = 10 },
		{ kind = "dustKick" },
	} },
}

local function build()
	local folder = Instance.new("Folder")
	folder.Name = FOLDER_NAME
	local old = workspace:FindFirstChild(FOLDER_NAME)
	if old then
		for _, c in old:GetChildren() do
			if c:IsA("LuaSourceContainer") then c.Parent = folder end -- keep the preview script
		end
		old:Destroy()
	end

	local report = {}
	for i, spec in MODELS do
		local ground = ORIGIN + Vector3.new((i - 1) * SPACING, 0, 0)
		local model = Instance.new("Model")
		model.Name = spec.name
		local host = Instance.new("Part")
		host.Name = "Strike"
		host.Size = Vector3.one
		host.Transparency = 1
		host.Anchored = true
		host.CanCollide, host.CanQuery, host.CanTouch = false, false, false
		host.CastShadow = false
		host.CFrame = CFrame.new(ground + Vector3.new(0, 0.5, 0))
		host.Parent = model
		model.PrimaryPart = host

		local A = {}
		-- height above the ground; the first request for a name fixes it.
		-- sideways: the attachment is tipped over so its emitters shoot along the ground instead of up.
		local function at(name, height, sideways)
			if not A[name] then
				local a = Instance.new("Attachment")
				a.Name = name
				a.CFrame = CFrame.new(0, height - 0.5, 0) * (sideways and CFrame.Angles(0, 0, math.rad(-90)) or CFrame.identity)
				a.Parent = host
				A[name] = a
			end
			return A[name]
		end

		for _, l in spec.layers do
			K[l.kind](at, l, spec.gain)
		end
		local seen, textures = {}, 0
		for _, d in model:GetDescendants() do
			if d:IsA("ParticleEmitter") and not seen[d.Texture] then seen[d.Texture] = true textures += 1 end
		end
		model.Parent = folder
		table.insert(report, ("%s: %d emitters, %d textures, at %s"):format(spec.name, #spec.layers, textures, tostring(ground)))
	end
	folder.Parent = workspace
	return table.concat(report, "\n")
end

-- the recording is always closed, even if the build throws
local rec = CHS:TryBeginRecording("Build " .. FOLDER_NAME)
local ok, result = pcall(build)
if rec then CHS:FinishRecording(rec, ok and Enum.FinishRecordingOperation.Commit or Enum.FinishRecordingOperation.Cancel) end
if not ok then error(result) end
return result
