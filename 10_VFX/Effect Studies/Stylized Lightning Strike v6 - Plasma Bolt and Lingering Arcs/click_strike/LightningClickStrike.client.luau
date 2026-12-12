--!strict
-- StarterPlayer.StarterPlayerScripts.LightningClickStrike (LocalScript)
-- Left click: a lightning strike appears where the mouse points.
-- Flow: click -> RemoteEvent "lighting" -> server check (LightningStrikeServer) -> every client plays the effect.
-- The effect is ReplicatedStorage["Lighting VFX"].lighting; its timing comes from the emitter attributes
-- EmitCount, EmitDelay and EmitDuration.

local Debris = game:GetService("Debris")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local MAX_DISTANCE = 300 -- how far from the camera a click can reach, in studs
local DEBRIS_AMOUNT = 5 -- flying chunks; only used if "Lighting VFX" contains a part named "lightingdebris"
local DEBRIS_LIFETIME = 1.5

local player = Players.LocalPlayer
local event = ReplicatedStorage:WaitForChild("lighting") :: RemoteEvent
local vfxFolder = ReplicatedStorage:WaitForChild("Lighting VFX")
local template = vfxFolder:WaitForChild("lighting") :: BasePart

-- Every strike goes in here, so clicks never land on an effect that is still playing.
local strikes = Instance.new("Folder")
strikes.Name = "LightningStrikes"
strikes.Parent = workspace

local function mouseWorldPosition(): Vector3?
	local camera = workspace.CurrentCamera
	local mouse = UserInputService:GetMouseLocation()
	local ray = camera:ViewportPointToRay(mouse.X, mouse.Y)

	local ignore: { Instance } = { strikes }
	if player.Character then
		table.insert(ignore, player.Character)
	end
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = ignore

	local hit = workspace:Raycast(ray.Origin, ray.Direction * MAX_DISTANCE, params)
	return if hit then hit.Position else nil
end

local function throwDebris(position: Vector3)
	local debrisTemplate = vfxFolder:FindFirstChild("lightingdebris")
	if not debrisTemplate or not debrisTemplate:IsA("BasePart") then
		return
	end
	for _ = 1, DEBRIS_AMOUNT do
		local chunk = debrisTemplate:Clone()
		chunk.Size = Vector3.new(math.random(1, 4), math.random(1, 4), math.random(1, 4))
		chunk.CFrame = CFrame.new(position + Vector3.new(0, 2, 0))
		chunk.Anchored = false
		chunk.Parent = strikes
		chunk.AssemblyLinearVelocity = Vector3.new(math.random(-40, 40), math.random(20, 50), math.random(-40, 40))
		Debris:AddItem(chunk, DEBRIS_LIFETIME)
	end
end

local function playStrike(position: Vector3)
	local strike = template:Clone()
	-- the template rests on the ground, so its centre is half its height above the hit point
	strike.CFrame = CFrame.new(position + Vector3.new(0, strike.Size.Y / 2, 0))
	strike.Parent = strikes

	local longest = 0
	for _, emitter in strike:GetDescendants() do
		if emitter:IsA("ParticleEmitter") then
			local count = emitter:GetAttribute("EmitCount") or 0
			local delay = emitter:GetAttribute("EmitDelay") or 0
			local duration = emitter:GetAttribute("EmitDuration") or 0
			longest = math.max(longest, delay + duration + emitter.Lifetime.Max)

			task.delay(delay, function()
				if count > 0 then
					emitter:Emit(count)
				elseif duration > 0 then
					emitter.Enabled = true
					task.delay(duration, function()
						emitter.Enabled = false
					end)
				end
			end)
		end
	end
	Debris:AddItem(strike, longest + 0.25) -- removed once the last particle has faded

	throwDebris(position)
end

UserInputService.InputBegan:Connect(function(input: InputObject, gameProcessed: boolean)
	if gameProcessed or input.UserInputType ~= Enum.UserInputType.MouseButton1 then
		return
	end
	local position = mouseWorldPosition()
	if position then
		event:FireServer(position)
	end
end)

event.OnClientEvent:Connect(function(position: unknown)
	if typeof(position) == "Vector3" then
		playStrike(position)
	end
end)
