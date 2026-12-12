local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local event = ReplicatedStorage:WaitForChild("lighting")
local vfx = ReplicatedStorage:WaitForChild("Lighting VFX")
local mouse = game.Players.LocalPlayer:GetMouse()

-- click: manda al server il punto sotto il mouse
mouse.Button1Down:Connect(function()
	event:FireServer(mouse.Hit.Position)
end)

-- il server risponde a tutti i client: qui parte l'effetto
event.OnClientEvent:Connect(function(position)
	local lighting = vfx.lighting:Clone()
	lighting.Position = position + Vector3.new(0, 0.5, 0)
	lighting.Parent = workspace
	Debris:AddItem(lighting, 2.2)

	for _, v in lighting:GetDescendants() do
		if v:IsA("ParticleEmitter") then
			task.delay(v:GetAttribute("EmitDelay") or 0, function()
				local count = v:GetAttribute("EmitCount") or 0
				if count > 0 then
					v:Emit(count)
				else
					v.Enabled = true
					task.wait(v:GetAttribute("EmitDuration") or 0)
					v.Enabled = false
				end
			end)
		end
	end

	for i = 1, 5 do
		local chunk = vfx.lightingdebris:Clone()
		chunk.Position = position + Vector3.new(0, 2, 0)
		chunk.Parent = workspace
		chunk.AssemblyLinearVelocity = Vector3.new(math.random(-40, 40), math.random(20, 50), math.random(-40, 40))
		Debris:AddItem(chunk, 1.5)
	end
end)
