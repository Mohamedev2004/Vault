--!strict
-- ServerScriptService.LightningStrikeServer (Script)
-- Receives a click position from a player, checks it, and tells every client to play the strike there.
-- The server only relays a visual effect: nothing here deals damage or changes game state.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local MAX_RANGE = 450 -- studs between the player's character and the strike
local COOLDOWN = 0.15 -- seconds between two strikes of the same player

local event = ReplicatedStorage:WaitForChild("lighting") :: RemoteEvent
local lastStrike: { [Player]: number } = {}

event.OnServerEvent:Connect(function(player: Player, position: unknown)
	if typeof(position) ~= "Vector3" then
		return
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root or not root:IsA("BasePart") then
		return
	end
	-- written as "not (<=)" so a NaN position fails the check too
	if not ((position - root.Position).Magnitude <= MAX_RANGE) then
		return
	end
	local now = os.clock()
	if now - (lastStrike[player] or 0) < COOLDOWN then
		return
	end
	lastStrike[player] = now

	event:FireAllClients(position)
end)

Players.PlayerRemoving:Connect(function(player: Player)
	lastStrike[player] = nil
end)
