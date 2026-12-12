---
aliases: [VFX Tutorials]
tags: [roblox, vfx, vfx-research, tutorial, luau]
type: tutorial
last_updated: 2026-11-10
status: draft
---
# VFX Tutorials (from the reverse-engineered effects)

Values come from [[AuraVFX]], [[Portal]], [[Parry and Collide]], [[Waterfall Variants]]. Code uses plain `ParticleEmitter` (not the Forge EmitModule). `TEX_*` = your own uploaded white/alpha texture ids. Code was **not run** in Studio for this note (Docs-General level); test before shipping.

```lua
-- helper used below
local function emitter(parent: Instance, props): ParticleEmitter
	local e = Instance.new("ParticleEmitter")
	e.LightInfluence = 0
	for k, v in props do (e :: any)[k] = v end
	e.Parent = parent
	return e
end
```

## 1. Soft energy aura
Dark body + glow body with the same texture (AuraVFX MainSmoke/Smoke2).
```lua
local seq = NumberSequence.new({NumberSequenceKeypoint.new(0,0.05), NumberSequenceKeypoint.new(0.5,0.9), NumberSequenceKeypoint.new(1,1.8)})
emitter(att, {Texture=TEX_SMOKE, Color=ColorSequence.new(Color3.new(0,0,0)), LightEmission=-0.3, Size=seq, Lifetime=NumberRange.new(1.3,1.8), Rate=20, Transparency=NumberSequence.new({NumberSequenceKeypoint.new(0,0.6), NumberSequenceKeypoint.new(1,1)})})
emitter(att, {Texture=TEX_SMOKE, Color=ColorSequence.new(Color3.fromHex("6d41ff"), Color3.fromHex("c107ff")), LightEmission=0.5, Size=seq, Lifetime=NumberRange.new(1.3,1.8), Rate=20})
```

## 2. Powerful impact
Flare, shards, drag (Parry/Collide). Burst with `:Emit`.
```lua
local flare = emitter(att, {Texture=TEX_FLARE, Enabled=false, Color=ColorSequence.new(Color3.fromHex("ffdd1d")), LightEmission=1, Size=NumberSequence.new(3,8), Lifetime=NumberRange.new(0.1,0.15), Squash=NumberSequence.new(0,-1.7), Rate=0})
local shard = emitter(att, {Texture=TEX_SHARD, Enabled=false, Speed=NumberRange.new(14,23), Drag=15, Orientation=Enum.ParticleOrientation.VelocityParallel, Lifetime=NumberRange.new(0.2,0.4), Acceleration=Vector3.new(0,-5.7,0), Rate=0})
flare:Emit(3); shard:Emit(24)
```

## 3. Depth with several emitters
Use ZOffset for order: dark behind (-1), glow middle (0), bright front (+1.5).
```lua
emitter(att, {Texture=TEX_BLOB, Color=ColorSequence.new(Color3.fromHex("2259b1")), ZOffset=-1.1, Size=NumberSequence.new(0,32), Lifetime=NumberRange.new(1)})
emitter(att, {Texture=TEX_BOLT, LightEmission=1, ZOffset=1.5, Size=NumberSequence.new(18), Lifetime=NumberRange.new(0.4), Rate=7})
```

## 4. Color transitions
3-stop sequence: hot, mid, cold (`ff0084 -> ca0ea5 -> 3c35ff`).
```lua
e.Color = ColorSequence.new({ColorSequenceKeypoint.new(0,Color3.fromHex("ff0084")), ColorSequenceKeypoint.new(0.5,Color3.fromHex("ca0ea5")), ColorSequenceKeypoint.new(1,Color3.fromHex("3c35ff"))})
```

## 5. Mesh + particles
Flat ring mesh scaling out while a particle ring fades (no mesh effects exist in the place; suggested).
```lua
local ring = Instance.new("Part"); ring.Anchored=true; ring.CanCollide=false; ring.Transparency=1; ring.Size=Vector3.new(1,0.1,1)
local d = Instance.new("Decal"); d.Texture=TEX_RING; d.Face=Enum.NormalId.Top; d.Parent=ring
ring.CFrame=hitCFrame; ring.Parent=workspace
local TS = game:GetService("TweenService")
TS:Create(ring, TweenInfo.new(0.4), {Size=Vector3.new(24,0.1,24)}):Play()
TS:Create(d, TweenInfo.new(0.4), {Transparency=1}):Play()
game:GetService("Debris"):AddItem(ring, 0.5)
```
(Decal on a transparent part: transparency of the decal itself fades it.)

## 6. Continuous trail
No trails in the place; use Roblox `Trail` between two attachments.
```lua
local t = Instance.new("Trail"); t.Attachment0=a0; t.Attachment1=a1; t.Texture=TEX_STREAK; t.Lifetime=0.3
t.Transparency=NumberSequence.new(0,1); t.LightEmission=1; t.Color=ColorSequence.new(Color3.fromHex("ffbc20")); t.Parent=a0.Parent
```

## 7. Radial effects
Spread 360 + Speed, or Shape Disc/Cylinder; VelocityPerpendicular for flat spin on the ground (waterfall rings).
```lua
emitter(att, {Texture=TEX_RING, Orientation=Enum.ParticleOrientation.VelocityPerpendicular, ZOffset=0.002, SpreadAngle=Vector2.new(360,360), Size=NumberSequence.new(0,12), Lifetime=NumberRange.new(0.6)})
```

## 8. Avoiding flat particles
Born small and transparent, vary Life/Size, rotate, add a dark layer, use negative LightEmission.
```lua
e.Size = NumberSequence.new({NumberSequenceKeypoint.new(0,0), NumberSequenceKeypoint.new(0.4,1.5), NumberSequenceKeypoint.new(1,0.5)})
e.Transparency = NumberSequence.new({NumberSequenceKeypoint.new(0,1), NumberSequenceKeypoint.new(0.25,0.3), NumberSequenceKeypoint.new(1,1)})
e.Lifetime = NumberRange.new(0.6, 1.2); e.Rotation = NumberRange.new(-60, 180); e.RotSpeed = NumberRange.new(-90, 90); e.LightEmission = -0.5
```

## 9. Blending textures
Same hue, different shapes: soft blob (additive) + hard cel flame (normal) + fine detail (additive, small).
```lua
emitter(att, {Texture=TEX_BLOB,   LightEmission=1,   Size=NumberSequence.new(4)})
emitter(att, {Texture=TEX_CELFLAME,LightEmission=0.2, Size=NumberSequence.new(3), FlipbookLayout=Enum.ParticleFlipbookLayout.Grid4x4})
emitter(att, {Texture=TEX_CURL,    LightEmission=1,   Size=NumberSequence.new(1.5), FlipbookLayout=Enum.ParticleFlipbookLayout.Grid4x4})
```

## 10. Synchronizing layers
Fire all layers in one pass, stagger with `task.delay` (like EmitDelay).
```lua
local function play(layers: {{e: ParticleEmitter, count: number, delay: number}})
	for _, l in layers do task.delay(l.delay, function() l.e:Emit(l.count) end) end
end
play({{e=flare,count=3,delay=0},{e=shard,count=24,delay=0.02},{e=smoke,count=5,delay=0.05}})
```

## Related
[[VFX Index]] · [[ParticleEmitter Analysis]] · [[Animation and Timing]] · [[Color Palettes]]
