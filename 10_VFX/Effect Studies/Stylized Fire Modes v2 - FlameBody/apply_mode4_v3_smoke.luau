-- SUPERSEDED by apply_mode4_v4_smoke.luau (owner asked for a darker smoke that wraps the flame).
-- Mode4_FlameBody v3: smoke taken from the vault's "Smoke" category (VFX Studio "Smoke" manifest).
-- Replaces only the SmokeTrail emitter of Workspace.StylizedFireModes.Mode4_FlameBody.
-- It does not touch colours, FlameBits, Specs or positions (the owner tunes those live).
-- v2 used 12437246241, which is not in the "Smoke" category: rejected by the owner.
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
-- 126533699507957 = "Images/smokeFlipbook" in Smoke_manifest.json: 4x4, 1024 px, grey-blue, flat-shaded puff
smoke.Texture = "rbxassetid://126533699507957"
smoke.FlipbookLayout = Enum.ParticleFlipbookLayout.Grid4x4
smoke.FlipbookMode = Enum.ParticleFlipbookMode.OneShot
smoke.FlipbookStartRandom = false
smoke.Orientation = Enum.ParticleOrientation.FacingCamera
smoke.LightInfluence, smoke.LightEmission, smoke.Brightness = 0, 0, 1
smoke.Color = ColorSequence.new(Color3.fromRGB(235, 232, 232)) -- the sheet is already grey
smoke.Size = ns({ {0, 1.5}, {1, 2.7} })
smoke.Transparency = ns({ {0, 1}, {0.15, 0.3}, {0.8, 0.42}, {1, 1} })
smoke.Lifetime = NumberRange.new(1.8, 2.3)
smoke.Rate = 1.4
-- fast start + drag: the puff clears the flame while its flipbook is still on the full frames
smoke.Speed = NumberRange.new(3.8, 4.6)
smoke.Drag = 1.3
smoke.Acceleration = Vector3.new(0, 0.8, 0)
smoke.SpreadAngle = Vector2.new(14, 14)
smoke.Rotation = NumberRange.new(-25, 25)
smoke.RotSpeed = NumberRange.new(-8, 8)
smoke.ZOffset = -0.6 -- drawn behind the flame
smoke.Parent = att

return "Mode4_FlameBody v3 smoke applied"
