-- Mode4_FlameBody v2: colour tweak + grey smoke + small fire-coloured emitters.
-- Applies in place to Workspace.StylizedFireModes.Mode4_FlameBody (does not rebuild or move anything).
-- Re-runnable: FlameBits and SmokeTrail are replaced, the other emitters are only re-tuned.
-- v1 values are in "Stylized Fire Modes v1/build_modes.luau".
local att = workspace.StylizedFireModes.Mode4_FlameBody.Fire.StylizedFire

local function ns(points)
	local kp = {}
	for _, p in points do table.insert(kp, NumberSequenceKeypoint.new(p[1], p[2], p[3] or 0)) end
	return NumberSequence.new(kp)
end
local function cs(points)
	local kp = {}
	for _, p in points do table.insert(kp, ColorSequenceKeypoint.new(p[1], Color3.fromRGB(p[2], p[3], p[4]))) end
	return ColorSequence.new(kp)
end

-- the fire's colour ramp: pale while young, salmon-red while it dissolves (v1 ended at 255,130,110)
local FIRE = cs({ {0, 255, 232, 215}, {0.45, 255, 208, 188}, {1, 255, 96, 82} })

-- 1) colours
att.StylizedFlame.Color = FIRE
att.StylizedFlame.LightEmission = 0.45 -- v1: 0.4
att.StylizedFlameInner.Color = ColorSequence.new(Color3.fromRGB(255, 176, 108)) -- v1: 255,165,85 (more lemon)
att.StylizedFlameInner.Brightness = 0.36 -- v1: 0.5; lower so the core stays cream instead of white

-- 2) small emitters in the fire's colour
att.Specs.Color = cs({ {0, 255, 240, 225}, {0.5, 255, 205, 185}, {1, 255, 96, 82} }) -- v1: white
att.Specs.Rate = 7 -- v1: 5

local function fresh(name)
	local old = att:FindFirstChild(name)
	if old then old:Destroy() end
	local e = Instance.new("ParticleEmitter")
	e.Name = name
	e:SetAttribute("Group", "Secondary")
	e.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
	e.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
	e.FlipbookStartRandom = false
	e.Orientation = Enum.ParticleOrientation.FacingCamera
	e.LightInfluence = 0
	return e
end

-- detached little flames: same sheet as Specs (15398107645) played OneShot, same colour ramp as the body
local bits = fresh("FlameBits")
bits.Texture = "rbxassetid://15398107645"
bits.LightEmission, bits.Brightness = 0.5, 1.25
bits.Color = FIRE
bits.Size = ns({ {0, 1.0}, {1, 1.3} })
bits.Transparency = ns({ {0, 0.3}, {0.1, 0}, {0.85, 0}, {1, 1} })
bits.Lifetime = NumberRange.new(0.7, 0.95)
bits.Rate = 1.6
bits.Speed = NumberRange.new(2.6, 4.2)
bits.SpreadAngle = Vector2.new(60, 60)
bits.Drag = 1.2
bits.Acceleration = Vector3.new(0, 1.0, 0)
bits.Rotation = NumberRange.new(0, 360)
bits.ZOffset = 0.3
bits.Parent = att

-- 3) smoke: SUPERSEDED by apply_mode4_v3_smoke.luau (the owner rejected this texture; run v3 after this file)
-- grey wisps, slightly transparent, drawn behind the flame
-- texture 12437246241 is from "Smoke and Clouds" in the texture library (not in the approved fire set)
local smoke = fresh("SmokeTrail")
smoke.Texture = "rbxassetid://12437246241"
smoke.LightEmission, smoke.Brightness = 0, 1
smoke.Color = ColorSequence.new(Color3.fromRGB(235, 232, 232)) -- the sheet is already blue-grey
smoke.Size = ns({ {0, 1.8}, {1, 3.0} })
smoke.Transparency = ns({ {0, 1}, {0.18, 0.4}, {0.7, 0.5}, {1, 1} })
smoke.Lifetime = NumberRange.new(1.8, 2.3)
smoke.Rate = 1.4
smoke.Speed = NumberRange.new(2.2, 3.0)
smoke.SpreadAngle = Vector2.new(12, 12)
smoke.Acceleration = Vector3.new(0, 0.5, 0)
smoke.Rotation = NumberRange.new(-20, 20)
smoke.RotSpeed = NumberRange.new(-8, 8)
smoke.ZOffset = -0.6
smoke.Parent = att

return "Mode4_FlameBody v2 applied"
