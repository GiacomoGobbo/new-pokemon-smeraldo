-- ============================================================
--  NEW POKEMON SMERALDO - gioco in compagnia via Internet
--  Serve mGBA per computer, versione 0.10 o successiva.
--
--  1) Apri il gioco in mGBA.
--  2) Menu Strumenti > Scripting... , poi File > Carica script
--     e scegli questo file.
--  3) Nella riga in basso della finestra Scripting scrivi:
--       chi ospita :  ospita()
--       gli altri  :  entra("INDIRIZZO DI CHI OSPITA")
--     Per uscire:     esci()
--
--  Se non vuoi scrivere il comando ogni volta, compila qui:
AVVIO     = ""          -- "ospita" oppure "entra" (vuoto = decido io)
INDIRIZZO = ""          -- per esempio "100.64.0.7" (solo per chi entra)
PORTA     = 5387        -- uguale per tutti
-- ============================================================

local Z, MAGIA, VER = 0x203D000, 0x324B4E4C, 10
local ANELLO, FUORI, DENTRO = 4096, Z + 0x10, Z + 0x1010
local modo            -- nil, "ospita", "entra"
local server, host
local ospiti = {}     -- id -> {s=socket, da=byte ricevuti, id=, ok=}
local nuovi = {}      -- collegamenti in attesa del saluto
local mioId, coda = 0, {}
local tick, schermo = 0, nil
local ultimo = ""

local function scrivi(t) console:log("[Amici] " .. t) end
local function stato(t)
  if t == ultimo then return end
  ultimo = t
  pcall(function()
    if not schermo then schermo = console:createBuffer("Amici"); schermo:setSize(400, 12) end
    schermo:clear(); schermo:print(t)
  end)
end

local function pacco(da, tipo, dati)
  dati = dati or ""
  local n = #dati + 4
  return string.char(n % 256, n // 256, da, tipo) .. dati
end

-- ---------- memoria del gioco
local function giocoPronto()
  local ok, v = pcall(function() return emu and emu:read32(Z) end)
  return ok and v == MAGIA
end

local function leggiUscita()
  local w, r = emu:read16(Z + 8), emu:read16(Z + 10)
  local n = (w - r) % 65536
  if n == 0 then return "" end
  if n > ANELLO then emu:write16(Z + 10, w); return "" end
  local p, t = r % ANELLO, {}
  local primo = math.min(n, ANELLO - p)
  t[1] = emu:readRange(FUORI + p, primo)
  if n > primo then t[2] = emu:readRange(FUORI, n - primo) end
  emu:write16(Z + 10, w)
  return table.concat(t)
end

local function svuotaCoda()
  while coda[1] do
    local b = coda[1]
    local w, r = emu:read16(Z + 12), emu:read16(Z + 14)
    if ANELLO - (w - r) % 65536 <= #b + 8 then return end
    for i = 1, #b do emu:write8(DENTRO + (w + i - 1) % ANELLO, b:byte(i)) end
    emu:write16(Z + 12, (w + #b) % 65536)
    table.remove(coda, 1)
  end
end

local function alGioco(b)
  coda[#coda + 1] = b
  if #coda > 4000 then coda = {} end      -- gioco fermo da molto tempo
end

-- ---------- rete
local function manda(c, b)
  if c.rotto then return end
  local i = 1
  while i <= #b do
    local ok, n = pcall(function() return c.s:send(b:sub(i)) end)
    if not ok or not n or n <= 0 then c.rotto = true; return end
    i = i + n
  end
end

local function ricevi(c)
  for _ = 1, 16 do
    local ok, pronto, err = pcall(function() return c.s:hasdata() end)
    if not ok or err then c.rotto = true; return end
    if not pronto then return end
    local ok2, b = pcall(function() return c.s:receive(4096) end)
    if not ok2 or not b or #b == 0 then c.rotto = true; return end
    c.da = c.da .. b
  end
end

-- toglie da c.da i pacchetti completi
local function pacchetti(c)
  local t, p = {}, 1
  while #c.da - p + 1 >= 4 do
    local n = c.da:byte(p) + c.da:byte(p + 1) * 256
    if n < 4 or n > 264 then c.rotto = true; break end
    if #c.da - p + 1 < n then break end
    t[#t + 1] = c.da:sub(p, p + n - 1)
    p = p + n
  end
  c.da = c.da:sub(p)
  return t
end

-- mGBA chiude una seconda volta i collegamenti dimenticati, e puo' spegnere
-- quello di un altro giocatore: percio' quelli chiusi restano in memoria.
local chiusi = {}
local function chiudi(c)
  chiusi[#chiusi + 1] = c.s
  pcall(function() c.s:close() end)
end

local function spegni()
  if giocoPronto() then emu:write8(Z + 4, 0) end
  for _, c in pairs(ospiti) do chiudi(c) end
  for _, c in ipairs(nuovi) do chiudi(c) end
  if server then chiudi({s = server}) end
  if host then chiudi(host) end
  ospiti, nuovi, server, host, modo, coda, mioId = {}, {}, nil, nil, nil, {}, 0
  stato("Non collegato.\n\nospita()           per aprire una partita\nentra(\"indirizzo\") per unirti a un amico")
end

local function elenco()
  local n = 1
  for _ in pairs(ospiti) do n = n + 1 end
  stato("Stai ospitando sulla porta " .. PORTA .. ".\nGiocatori collegati: " .. n .. " su 4\n\nesci() per chiudere")
end

local function giroOspite()
  if server then
    local ok, c = pcall(function() return server:hasdata() end)
    if ok and c then
      local ok2, s = pcall(function() return server:accept() end)
      if ok2 and s then nuovi[#nuovi + 1] = {s = s, da = "", t = 0} end
    end
  end
  -- chi arriva deve prima salutare con la versione giusta
  for i = #nuovi, 1, -1 do
    local c = nuovi[i]
    c.t = c.t + 1
    ricevi(c)
    if not c.rotto and #c.da >= 9 then
      local n = 9
      if c.da:sub(1, 8) ~= pacco(255, 102, "NPS2") then c.rotto = true
      elseif c.da:byte(9) ~= VER then manda(c, pacco(255, 101, "\1")); c.rotto = true
      else
        c.da = c.da:sub(n + 1)
        for id = 1, 3 do if not ospiti[id] then c.id = id; break end end
        if c.id then
          ospiti[c.id] = c
          manda(c, pacco(255, 100, string.char(c.id)))
          scrivi("Un giocatore si e' collegato (posto " .. c.id + 1 .. ").")
          table.remove(nuovi, i); c.t = nil; elenco()
        else manda(c, pacco(255, 101, "\2")); c.rotto = true end
      end
    end
    if c.t and (c.rotto or c.t > 600) then chiudi(c); table.remove(nuovi, i) end
  end
  for id, c in pairs(ospiti) do
    ricevi(c)
    local t = {}
    for _, b in ipairs(pacchetti(c)) do
      if b:byte(4) < 100 then
        b = b:sub(1, 2) .. string.char(id) .. b:sub(4)
        alGioco(b); t[#t + 1] = b
      end
    end
    if #t > 0 then
      local b = table.concat(t)
      for j, d in pairs(ospiti) do if j ~= id then manda(d, b) end end
    end
  end
  if giocoPronto() then
    local b = leggiUscita()
    if #b > 0 then for _, d in pairs(ospiti) do manda(d, b) end end
  end
  for id = 1, 3 do
    local c = ospiti[id]
    if c and c.rotto then
      chiudi(c); ospiti[id] = nil
      local b = pacco(id, 11)
      alGioco(b)
      for _, d in pairs(ospiti) do manda(d, b) end
      scrivi("Il giocatore al posto " .. id + 1 .. " e' uscito."); elenco()
    end
  end
end

local function giroEntrato()
  ricevi(host)
  for _, b in ipairs(pacchetti(host)) do
    local t = b:byte(4)
    if t == 100 then
      mioId = b:byte(5); host.ok = true
      scrivi("Collegato! Sei il giocatore " .. mioId + 1 .. ".")
      stato("Collegato: sei il giocatore " .. mioId + 1 .. ".\n\nesci() per scollegarti")
    elseif t == 101 then
      scrivi(b:byte(5) == 1 and "Lo script di chi ospita ha un'altra versione: usate lo stesso file."
        or "La partita e' piena (massimo 4 giocatori).")
      spegni(); return
    elseif host.ok then alGioco(b) end
  end
  if host.ok and giocoPronto() then
    local b = leggiUscita()
    if #b > 0 then manda(host, b) end
  end
  if host.rotto then
    scrivi("Il collegamento si e' interrotto. Per riprovare scrivi di nuovo entra(\"indirizzo\").")
    spegni()
  end
end

local function giro()
  if not modo then return end
  tick = tick + 1
  if giocoPronto() and (modo == "ospita" or (host and host.ok)) then
    -- anche dopo un riavvio o un salvataggio istantaneo
    if emu:read8(Z + 4) ~= 1 or emu:read8(Z + 5) ~= mioId then
      emu:write16(Z + 10, emu:read16(Z + 8)); emu:write8(Z + 5, mioId); emu:write8(Z + 4, 1)
    end
  end
  if modo == "ospita" then giroOspite() elseif modo == "entra" then giroEntrato() end
  if modo and giocoPronto() then svuotaCoda() end
end

-- ---------- comandi
function ospita(porta)
  spegni(); PORTA = porta or PORTA
  local s = socket.tcp()
  local aperto, err = s:bind(nil, PORTA)
  if not aperto then chiudi({s = s}); scrivi("Non riesco ad aprire la porta " .. PORTA .. ": " .. tostring(err)); return end
  local ok, err2 = s:listen(4)
  if not ok then scrivi("Non riesco ad ascoltare: " .. tostring(err2)); chiudi({s = s}); return end
  server, modo, mioId = s, "ospita", 0
  scrivi("Partita aperta sulla porta " .. PORTA .. ". Dai il tuo indirizzo agli amici.")
  elenco()
end

function entra(indirizzo, porta)
  spegni(); PORTA = porta or PORTA
  indirizzo = indirizzo or INDIRIZZO
  if indirizzo == "" then scrivi("Scrivi l'indirizzo: entra(\"100.64.0.7\")"); return end
  scrivi("Mi collego a " .. indirizzo .. "...")
  local s = socket.tcp()
  local collegato, err = s:connect(indirizzo, PORTA)
  if not collegato then chiudi({s = s}); scrivi("Collegamento non riuscito: " .. tostring(err)); return end
  host, modo = {s = s, da = ""}, "entra"
  manda(host, pacco(255, 102, "NPS2") .. string.char(VER))
  stato("Collegamento in corso...")
end

function esci() spegni(); scrivi("Scollegato.") end

callbacks:add("frame", giro)
spegni()
scrivi("Pronto. Scrivi ospita() oppure entra(\"indirizzo\").")
if AVVIO == "ospita" then ospita() elseif AVVIO == "entra" then entra(INDIRIZZO) end
