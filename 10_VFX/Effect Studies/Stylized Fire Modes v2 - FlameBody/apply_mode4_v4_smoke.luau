-- Mode4_FlameBody v4: darker smoke that wraps the flame instead of only rising above it.
-- Same texture as v3 (126533699507957, vault "Smoke" category). Replaces only the SmokeTrail emitter of
-- Workspace.StylizedFireModes.Mode4_FlameBody; colours, FlameBits, Specs and positions are not touched.
-- Supersedes apply_mode4_v3_smoke.luau (light grey plume, SpreadAngle 14, Size 1.5 -> 2.7).
local att = workspace.StylizedFireModes.Mode4_FlameBody.Fire.StylizedFire

local function ns(points)
	local kp = {}
	for _, p in points do table.insert(kp, NumberSequenceKeypoint.new(p[1], p[2], p[3] or 0)) end
	return NumberSequence.new(kp)
end

local old = att:FindFirstChild("SmokeTrail")
if old then old:Destroy() end

local smoke = Instance.new("ParticleEmitter")
smoke.Name = "SmokeTrail"
smoke:SetAttribute("Group", "Secondary")
smoke.Texture = "rbxassetid://126533699507957"
smoke.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
smoke.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
smoke.FlipbookStartRandom = false
smoke.Orientation = Enum.ParticleOrientation.FacingCamera
smoke.LightInfluence, smoke.LightEmission, smoke.Brightness = 0, 0, 1

-- OWNER'S LIVE VALUES (set by hand in Studio on 2026-11-11, kept as they are):
smoke.Color = ColorSequence.new(Color3.fromRGB(84, 51, 51)) -- dark warm brown; my last grey was 128,126,136
smoke.Rate = 2 -- my value was 3.5

-- wrap: the puffs leave the centre in every direction, slowly, and are larger than the flame body (4.0 -> 4.6),
-- so they show as a ring around its silhouette. ZOffset keeps them behind the fire.
smoke.SpreadAngle = Vector2.new(180, 180) -- v3: 14
smoke.Size = ns({ {0, 3.2}, {1, 4.8} }) -- v3: 1.5 -> 2.7
smoke.Speed = NumberRange.new(1.8, 2.6) -- v3: 3.8 - 4.6
smoke.Drag = 1.5
smoke.Acceleration = Vector3.new(0, 0.9, 0)
smoke.Lifetime = NumberRange.new(1.5, 1.9)
-- more opaque than v3 (0.3 -> 0.42): a dark tint at high transparency disappears on dark backgrounds
smoke.Transparency = ns({ {0, 1}, {0.12, 0.1}, {0.7, 0.25}, {1, 1} })
smoke.Rotation = NumberRange.new(0, 360)
smoke.RotSpeed = NumberRange.new(-10, 10)
smoke.ZOffset = -0.6
smoke.Parent = att

return "Mode4_FlameBody v4 smoke applied"
