# Templates de Engenharia de Execucao (MT5, cTrader e TradingView)

Estes codigos sao ferramentas de **protecao mecanica de risco (anti-tilt)** e **contexto institucional + filtro de regime**, nunca robos de promessa de lucro facil.

---

## 1. MetaTrader 5 (MQL5) - SenhorX_RiskGuardian.mq5

Trava mecanica de stop diario, teto de lucro diario (regra de consistencia), alerta automatico de Modo Defesa (-2% DD) e liberacao de Risco Assimetrico (+3% colchao).

```mql5
//+------------------------------------------------------------------+
//|                                      SenhorX_RiskGuardian.mq5    |
//|            Trava Mecanica de Risco, Anti-Tilt e Convexidade      |
//+------------------------------------------------------------------+
#property strict
#include <Trade\Trade.mqh>

input double MaxDailyLossPct   = 1.25;  // Stop Diario Rigido (%)
input double MaxDailyProfitPct = 2.50;  // Teto de Lucro Diario (Regra de Consistencia %)
input double DefenseModeDDPct  = 2.00;  // Drawdown para ativar Modo Defesa (%)
input double HouseMoneyPct     = 3.00;  // Colchao de lucro para liberar Dinheiro da Casa (%)

CTrade trade;
double initialBalance  = 0.0;
double startDayBalance = 0.0;
double peakBalance     = 0.0;
int    lastDay         = -1;
bool   tradingLocked   = false;

int OnInit()
{
   initialBalance  = AccountInfoDouble(ACCOUNT_BALANCE);
   startDayBalance = initialBalance;
   peakBalance     = initialBalance;
   return(INIT_SUCCEEDED);
}

void CloseAllPositions()
{
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      ulong ticket = PositionGetTicket(i);
      if(ticket > 0) trade.PositionClose(ticket);
   }
}

void OnTick()
{
   MqlDateTime dt;
   TimeCurrent(dt);

   if(dt.day != lastDay)
   {
      lastDay         = dt.day;
      startDayBalance = AccountInfoDouble(ACCOUNT_BALANCE);
      tradingLocked   = false;
   }

   double equity = AccountInfoDouble(ACCOUNT_EQUITY);
   if(equity > peakBalance) peakBalance = equity;

   double dailyPnLPct = ((equity - startDayBalance) / startDayBalance) * 100.0;
   double totalDDPct  = ((peakBalance - equity) / peakBalance) * 100.0;
   double cushionPct  = ((equity - initialBalance) / initialBalance) * 100.0;

   if(dailyPnLPct <= -MaxDailyLossPct)
   {
      tradingLocked = true;
      CloseAllPositions();
      Comment("SENHOR X: STOP DIARIO ATINGIDO (-", DoubleToString(MaxDailyLossPct,2), "%). PLATAFORMA BLOQUEADA.");
      return;
   }

   if(dailyPnLPct >= MaxDailyProfitPct)
   {
      tradingLocked = true;
      CloseAllPositions();
      Comment("SENHOR X: TETO DE LUCRO DIARIO ATINGIDO (+", DoubleToString(MaxDailyProfitPct,2), "%). PROTEJA O GANHO.");
      return;
   }

   if(tradingLocked && PositionsTotal() > 0)
   {
      CloseAllPositions();
   }

   string status = "RISCO BASE (0.25% - 0.50%)";
   if(totalDDPct >= DefenseModeDDPct)
      status = "MODO DEFESA: CORTE O RISCO PELA METADE!";
   else if(cushionPct >= HouseMoneyPct)
      status = "DINHEIRO DA CASA ATIVO: ATE 0.75%-1.0% EM SETUP A+";

   Comment("SENHOR X GUARDIAN | Dia: ", DoubleToString(dailyPnLPct,2), "% | DD: ", DoubleToString(totalDDPct,2), "% | Colchao: ", DoubleToString(cushionPct,2), "% | ", status);
}
```

---

## 2. cTrader (C# cBot) - SenhorXRiskGuardian.cs

```csharp
using System;
using cAlgo.API;

namespace cAlgo.Robots
{
    [Robot(TimeZone = TimeZones.EasternStandardTime, AccessRights = AccessRights.None)]
    public class SenhorXRiskGuardian : Robot
    {
        [Parameter("Stop Diario Rigido (%)", DefaultValue = 1.25)]
        public double MaxDailyLossPct { get; set; }

        [Parameter("Teto de Lucro Diario (%)", DefaultValue = 2.50)]
        public double MaxDailyProfitPct { get; set; }

        [Parameter("Drawdown Modo Defesa (%)", DefaultValue = 2.00)]
        public double DefenseModeDDPct { get; set; }

        [Parameter("Colchao Dinheiro da Casa (%)", DefaultValue = 3.00)]
        public double HouseMoneyPct { get; set; }

        private double _initialBalance;
        private double _startDayBalance;
        private double _peakBalance;
        private int _lastDay = -1;
        private bool _tradingLocked = false;

        protected override void OnStart()
        {
            _initialBalance = Account.Balance;
            _startDayBalance = _initialBalance;
            _peakBalance = _initialBalance;
        }

        protected override void OnTick()
        {
            if (Server.Time.Day != _lastDay)
            {
                _lastDay = Server.Time.Day;
                _startDayBalance = Account.Balance;
                _tradingLocked = false;
            }

            if (Account.Equity > _peakBalance)
                _peakBalance = Account.Equity;

            double dailyPnLPct = ((Account.Equity - _startDayBalance) / _startDayBalance) * 100.0;
            double totalDDPct = ((_peakBalance - Account.Equity) / _peakBalance) * 100.0;
            double cushionPct = ((Account.Equity - _initialBalance) / _initialBalance) * 100.0;

            if (dailyPnLPct <= -MaxDailyLossPct)
            {
                _tradingLocked = true;
                CloseAll();
                Chart.DrawStaticText("SX_Status", "SENHOR X: STOP DIARIO ATINGIDO. OPERACOES BLOQUEADAS.", VerticalAlignment.Top, HorizontalAlignment.Left, Color.Red);
                return;
            }

            if (dailyPnLPct >= MaxDailyProfitPct)
            {
                _tradingLocked = true;
                CloseAll();
                Chart.DrawStaticText("SX_Status", "SENHOR X: TETO DE LUCRO DIARIO ATINGIDO. ENCERRE O DIA.", VerticalAlignment.Top, HorizontalAlignment.Left, Color.Gold);
                return;
            }

            if (_tradingLocked && Positions.Count > 0)
            {
                CloseAll();
            }

            string mode = "RISCO BASE (0.25% - 0.50%)";
            if (totalDDPct >= DefenseModeDDPct)
                mode = "MODO DEFESA (METADE DO LOTE)";
            else if (cushionPct >= HouseMoneyPct)
                mode = "DINHEIRO DA CASA (0.75%-1.0% SETUP A+)";

            Chart.DrawStaticText("SX_Status", $"SENHOR X GUARDIAN | Dia: {dailyPnLPct:F2}% | DD: {totalDDPct:F2}% | Colchao: {cushionPct:F2}% | {mode}", VerticalAlignment.Top, HorizontalAlignment.Left, Color.White);
        }

        private void CloseAll()
        {
            foreach (var pos in Positions)
                ClosePosition(pos);
        }
    }
}
```

---

## 3. TradingView (Pine Script v5) - Senhor X ICT Context & Regime HUD

Plota Killzones (Asia, Londres, NY AM), zona proibida (NY Lunch), PDH/PDL, Midnight Open (00:00 NY), 08:30 Open e calcula em tempo real o **Regime de Volatilidade (Range Asiatico / ATR Diario)** para bloquear dias Seek & Destroy.

```pinescript
//@version=5
indicator("Senhor X - ICT Context & Regime HUD (v4)", overlay=true, max_lines_count=50)

tz = "America/New_York"

inAsia    = not na(time(timeframe.period, "2000-0000", tz))
inLondon  = not na(time(timeframe.period, "0200-0500", tz))
inNYAM    = not na(time(timeframe.period, "0830-1100", tz))
inNYLunch = not na(time(timeframe.period, "1200-1330", tz))

bgcolor(inAsia    ? color.new(color.gray, 92)   : na, title="Asia Range")
bgcolor(inLondon  ? color.new(color.blue, 92)   : na, title="London Killzone")
bgcolor(inNYAM    ? color.new(color.orange, 90) : na, title="NY AM Killzone")
bgcolor(inNYLunch ? color.new(color.red, 92)    : na, title="NY Lunch (Evitar)")

// PDH / PDL e ATR(14) Diario
pdh      = request.security(syminfo.tickerid, "D", high[1], lookahead=barmerge.lookahead_on)
pdl      = request.security(syminfo.tickerid, "D", low[1],  lookahead=barmerge.lookahead_on)
dailyATR = request.security(syminfo.tickerid, "D", ta.atr(14)[1], lookahead=barmerge.lookahead_on)

plot(pdh, "PDH (BSL)", color=color.new(color.red, 20), style=plot.style_stepline, linewidth=1)
plot(pdl, "PDL (SSL)", color=color.new(color.green, 20), style=plot.style_stepline, linewidth=1)

// Calculo do Range Asiatico
var float asiaHigh = na
var float asiaLow  = na

if inAsia and not inAsia[1]
    asiaHigh := high
    asiaLow  := low
else if inAsia
    asiaHigh := math.max(asiaHigh, high)
    asiaLow  := math.min(asiaLow, low)

asiaRange = not na(asiaHigh) and not na(asiaLow) ? (asiaHigh - asiaLow) : 0.0
asiaRatio = dailyATR > 0 ? (asiaRange / dailyATR) * 100.0 : 0.0

// Midnight Open (00:00 NY) e 08:30 Open
var float midnightOpen = na
var float open830      = na

if hour(time, tz) == 0 and minute(time, tz) == 0
    midnightOpen := open
if hour(time, tz) == 8 and minute(time, tz) == 30
    open830 := open

plot(midnightOpen, "Midnight Open (00:00 NY)", color=color.new(color.yellow, 20), style=plot.style_stepline)
plot(open830,      "08:30 Open (NY)",          color=color.new(color.aqua, 20),   style=plot.style_stepline)

// Painel HUD do Senhor X
var table hud = table.new(position.top_right, 2, 5, bgcolor=color.new(color.black, 20), border_color=color.orange, border_width=1)

if barstate.islast
    zoneText = inNYAM ? "NY AM (ALTA PROB.)" : inLondon ? "LONDON KZ" : inNYLunch ? "NY LUNCH (PROIBIDO)" : "FORA DE KILLZONE"
    zoneCol  = inNYAM ? color.orange : inLondon ? color.aqua : inNYLunch ? color.red : color.gray

    regimeText = asiaRatio < 15.0 ? "TRAVADO / CHOP (<15% ATR)" : asiaRatio > 60.0 ? "ESTICADO (>60% ATR)" : "FAVORAVEL (" + str.tostring(asiaRatio, "#.0") + "% ATR)"
    regimeCol  = asiaRatio < 15.0 ? color.red : asiaRatio > 60.0 ? color.yellow : color.lime

    table.cell(hud, 0, 0, "SENHOR X HUD", text_color=color.orange, text_size=size.small)
    table.cell(hud, 1, 0, zoneText, text_color=zoneCol, text_size=size.small)
    table.cell(hud, 0, 1, "1. Regime:", text_color=color.white, text_size=size.tiny)
    table.cell(hud, 1, 1, regimeText, text_color=regimeCol, text_size=size.tiny)
    table.cell(hud, 0, 2, "2. Liquidez:", text_color=color.white, text_size=size.tiny)
    table.cell(hud, 1, 2, "Varreu PDH/PDL/Sessao?", text_color=color.silver, text_size=size.tiny)
    table.cell(hud, 0, 3, "3. Gatilho:", text_color=color.white, text_size=size.tiny)
    table.cell(hud, 1, 3, "MSS + Displacement + FVG", text_color=color.silver, text_size=size.tiny)
    table.cell(hud, 0, 4, "4. Risco:", text_color=color.white, text_size=size.tiny)
    table.cell(hud, 1, 4, "0.25%-0.50% | Min 1:2", text_color=color.lime, text_size=size.tiny)
```

---

## 4. TradingView (Pine Script v5) - Senhor X VWAP, Desvios & Opening Range (ORB)

Indicador multi-mercado (Futuros, Acoes e Cripto) com VWAP Diaria, Bandas de Desvio Padrao ($\pm 1\sigma$ e $\pm 2\sigma$), Opening Range (ORB 30m) e alertas prontos para automacao via Webhook.

```pinescript
//@version=5
indicator("Senhor X - VWAP + Desvios + ORB", overlay=true)

tz      = input.string("America/New_York", "Fuso Horario da Sessao")
orbSess = input.session("0930-1000", "Janela Opening Range (ORB)")

// VWAP Diaria e Desvios Padrao
[vwapVal, upper1, lower1] = ta.vwap(hlc3, timeframe.change("D"), 1.0)
[_,       upper2, lower2] = ta.vwap(hlc3, timeframe.change("D"), 2.0)

plot(vwapVal, "VWAP Diaria", color=color.orange, linewidth=2)
plot(upper1,  "+1 Desvio",   color=color.new(color.aqua, 40))
plot(lower1,  "-1 Desvio",   color=color.new(color.aqua, 40))
plot(upper2,  "+2 Desvios",  color=color.new(color.red, 30))
plot(lower2,  "-2 Desvios",  color=color.new(color.green, 30))

// Opening Range (ORB)
inORB = not na(time(timeframe.period, orbSess, tz))
var float orbHigh = na
var float orbLow  = na

if inORB and not inORB[1]
    orbHigh := high
    orbLow  := low
else if inORB
    orbHigh := math.max(orbHigh, high)
    orbLow  := math.min(orbLow, low)

plot(not inORB ? orbHigh : na, "ORB High", color=color.new(color.yellow, 10), style=plot.style_stepline)
plot(not inORB ? orbLow  : na, "ORB Low",  color=color.new(color.yellow, 10), style=plot.style_stepline)

// Alertas para Automacao (Webhook)
alertcondition(ta.crossover(close, orbHigh),  "ORB Breakout Alta",  "Senhor X Alerta: Rompimento de Alta do Opening Range!")
alertcondition(ta.crossunder(close, orbLow),  "ORB Breakout Baixa", "Senhor X Alerta: Rompimento de Baixa do Opening Range!")
alertcondition(ta.cross(close, vwapVal),      "Toque na VWAP",      "Senhor X Alerta: Preco testando a VWAP Diaria!")
```
