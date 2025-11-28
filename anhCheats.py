# Modded by Akab0b (https://github.com/AkaBobur/anhCheats)
# uncompyle6 version 3.9.0
# Python bytecode version base 2.4 (62061)
# Decompiled from: Python 3.8.10 (default, Nov 22 2023, 10:22:35) 
# [GCC 9.4.0]
# Embedded file name: ./python/anhCheats.py
# Compiled at: 1993-06-18 07:58:41
from serverimports import *
import wic

def _________UNITS_________():
    pass


def ___Units__Reinforcement():
    pass


def AddRP(anApAmount=5000):
    DebugMessage('anhCheats::AddRP')
    try:
        AddAPToPlayer(anApAmount)
    except Exception:
        DebugMessage('anhCheats::AddRP can not add RP.')


def AddUnits(*someUnitsType):
    DebugMessage('anhCheats::AddUnits')
    theGame.ShowGUIChunk('reinforcements')
    for aUnitType in someUnitsType:
        aUnitType = GetUnitType(aUnitType)
        DebugMessage('anhCheats::AddUnits aUnitType = %s' % aUnitType)
        try:
            AddToSPReinforcement(aUnitType, -1, 0)
        except Exception:
            DebugMessage('anhCheats::AddUnits can not add the unittype: %s to the reinforcements menu.' % aUnitType)


def RemoveUnits(*someUnitsType):
    DebugMessage('anhCheats::RemoveUnits')
    for aUnitType in someUnitsType:
        aUnitType = GetUnitType(aUnitType)
        DebugMessage('anhCheats::RemoveUnits aUnitType = %s' % aUnitType)
        try:
            wicg.SetUnitCostForSPRole(aUnitType, -1, 'REBATE_REBATED')
            del si.theBuyMenu[aUnitType]
        except Exception:
            DebugMessage('anhCheats::RemoveUnitType can not remove the unittype: %s from the reinforcements menu.' % aUnitType)


def RemoveAllUnits():
    DebugMessage('anhCheats::RemoveUnits')
    theGame.HideGUIChunk('reinforcements')
    try:
        for unitType in si.theBuyMenu:
            wicg.SetUnitCostForSPRole(unitType, -1, 'REBATE_REBATED')

        si.theBuyMenu = {}
    except Exception:
        DebugMessage('anhCheats::ClearReinforcement Error!.')


def ToggleReinforcementUnit(aUnitType):
    DebugMessage('anhCheats::ToggleReinforcementUnit')
    aUnitType = GetUnitType(aUnitType)
    DebugMessage('anhCheats::ToggleReinforcementUnit = %s' % aUnitType)
    if UnitAddedTest(aUnitType):
        RemoveUnits(aUnitType)
    else:
        AddUnits(aUnitType)


def UnitAddedTest(aUnitType):
    DebugMessage('anhCheats::UnitAddedTest')
    try:
        if aUnitType in si.theBuyMenu:
            return True
        return False
    except Exception:
        DebugMessage('anhCheats::UnitAddedTest Error')
        return False


def ___Units__Creations():
    pass


def CreateUnits(*someUnitsType):
    DebugMessage('anhCheats::CreateUnits')
    import wicp
    posToCreateUnitsAt = wicp.MouseToWorld()
    if posToCreateUnitsAt is None:
        return
    for aUnitType in someUnitsType:
        aUnitType = GetUnitType(aUnitType)
        DebugMessage('anhCheats::CreateUnits aUnitType = %s' % aUnitType)
        anhCreateUnit(aUnitType, posToCreateUnitsAt)

    return


def CreateTeamUnits(aTeam, *someUnitsType):
    DebugMessage('anhCheats::CreateTeamUnits')
    import wicp
    posToCreateUnitsAt = wicp.MouseToWorld()
    if posToCreateUnitsAt is None:
        return
    for aUnitType in someUnitsType:
        aUnitType = GetUnitType(aUnitType, aTeam)
        DebugMessage('anhCheats::CreateTeamUnits aUnitType = %s' % aUnitType)
        anhCreateUnit(aUnitType, posToCreateUnitsAt)

    return


def anhCreateUnit(aUnitType, aPos):
    DebugMessage('anhCheats::CreateUnit: %s, %s ' % (aUnitType, aPos))
    if isinstance(aUnitType, str):
        aUnitTypeHash = base.StringToInt(aUnitType)
    try:
        wic.game.CreateUnit(aUnitTypeHash, GetVector3(aPos), 0.0, PLAYER_HUMAN, thePlayers[PLAYER_HUMAN].myTeam)
    except Exception:
        DebugMessage('anhCheats::CreateUnit: ERROR!! cant create %s (%s)  at %s ' % (aUnitTypeHash, aUnitType, aPos))
        return False


def ___Selected_Units():
    pass


def KillUnits():
    DebugMessage('anhCheats::KillUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetHealth(0)
        except Exception:
            DebugMessage('anhCheats::KillUnits: ERROR! Cant kill unitId = %s' % unitId)


def HealUnits():
    DebugMessage('anhCheats::HealUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetHealth(unit.MaxHealth)
        except Exception:
            DebugMessage('anhCheats::HealUnits: ERROR! Cant heal unitId = %s' % unitId)


def SetTeamOnUnits(aNewTeam):
    DebugMessage('anhCheats::SetTeamOnUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    if isinstance(aNewTeam, str):
        aNewTeam = TeamNameToId(aNewTeam)
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetTeam(aNewTeam)
        except Exception:
            DebugMessage('anhCheats::SetTeamOnUnits: ERROR! Cant change team on unitId = %s' % unitId)


def SetOwnerOnUnits(aNewPlayerId):
    DebugMessage('anhCheats::SetOwnerOnUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetOwner(aNewPlayerId)
        except Exception:
            DebugMessage('anhCheats::SetOwnerOnUnits: ERROR! Cant change owner on unitId = %s' % unitId)


def MakeEliteUnits():
    DebugMessage('anhCheats::MakeEliteUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetExperienceLevel(4)
        except Exception:
            DebugMessage('anhCheats::MakeEliteUnits: ERROR! Cant make unitId = %s elit.' % unitId)


def SetExperienceOnUnits(aLevel):
    DebugMessage('anhCheats::SetExperienceOnUnits')
    selectedUnits = wic.player.GetSelectedUnits()
    for unitId in selectedUnits:
        try:
            unit = wic.game.Units[unitId]
            unit.SetExperienceLevel(aLevel)
        except Exception:
            DebugMessage('anhCheats::SetExperienceOnUnits: ERROR! Cant set experience on unitId = %s' % unitId)


def _________TA_________():
    pass


def SetMaxTA(anTAAmount=100):
    try:
        theGame.ShowGUIChunk('support')
        thePlayers[PLAYER_HUMAN].myMaxTacticalAid = thePlayers[PLAYER_HUMAN].myMaxTacticalAid + anTAAmount
    except Exception:
        DebugMessage('anhCheats::SetMaxTA Failed')
        return

    return


def AddTAPoints(anTAAmount=100):
    try:
        theGame.ShowGUIChunk('support')
        SetMaxTA(anTAAmount)
        thePlayers[PLAYER_HUMAN].myTacticalAid = anTAAmount
    except Exception:
        DebugMessage('anhCheats::AddTAPoints Failed')
        return

    return


def TATrickle(aDelay, aValue):
    try:
        thePlayers[PLAYER_HUMAN].myTacticalAid += aValue
        Delay(aDelay, Action(TATrickle, aDelay, aValue))
    except Exception:
        DebugMessage('anhCheats::TATrickle Failed')
        return

    return


def AddTATypes(*someTaTypes):
    theGame.ShowGUIChunk('support')
    for aTA in someTaTypes:
        aTA = GetTaType(aTA)
        DebugMessage('anhCheats::AddTATypes aTA = %s' % aTA)
        try:
            AddSupportWeapon(PLAYER_HUMAN, aTA)
        except Exception:
            DebugMessage('anhCheats::AddTATypes can not add %s to the TA menu.' % aTA)


def RemoveTa(*someTaTypes):
    for aTA in someTaTypes:
        aTA = GetTaType(aTA)
        DebugMessage('anhCheats::RemoveTa aTA = %s' % aTA)
        try:
            RemoveSupportWeapon(PLAYER_HUMAN, aTA)
        except Exception:
            DebugMessage('anhCheats::RemoveTa can not remove %s from the TA menu.' % aTA)


def RemovaAllTa():
    theGame.HideGUIChunk('support')
    try:
        ClearSupportWeapons(PLAYER_HUMAN)
    except Exception:
        DebugMessage('anhCheats::RemovaAllTa Failed')
        return

    return


def ToggleTA(aTA):
    DebugMessage('anhCheats::ToggleTA')
    aTA = GetTaType(aTA)
    DebugMessage('anhCheats::ToggleTA = %s' % aTA)
    if IsTaAdded(aTA):
        RemoveTa(aTA)
    else:
        AddTATypes(aTA)


def IsTaAdded(aType):
    DebugMessage('anhCheats::IsTaAdded')
    try:
        if PLAYER_HUMAN in si.theTAs:
            if aType in si.theTAs[PLAYER_HUMAN]:
                return True
    except Exception:
        DebugMessage('anhCheats::IsTaAdded: ERROR!! %s' % aType)

    return False


def ___DropTA__():
    pass


def DropTa(*someTaTypes):
    DebugMessage('anhCheats::DropTa')
    import wicp
    posToDropTaAt = wicp.MouseToWorld()
    if posToDropTaAt is None:
        return
    for aTA in someTaTypes:
        aTA = GetTaType(aTA)
        DebugMessage('anhCheats::DropTa aTA = %s' % aTA)
        try:
            TA_Position(0, posToDropTaAt, None, aTA)
            TaMarker(posToDropTaAt, 15)
        except Exception:
            DebugMessage('anhCheats::DropTa: ERROR!! %s' % aTA)

    return


def DropTeamTa(aTeam, *someTaTypes):
    DebugMessage('anhCheats::DropTeamTa')
    import wicp
    posToDropTaAt = wicp.MouseToWorld()
    if posToDropTaAt is None:
        return
    for aTA in someTaTypes:
        aTA = GetTaType(aTA, aTeam)
        DebugMessage('anhCheats::DropTeamTa aTA = %s' % aTA)
        try:
            TA_Position(0, posToDropTaAt, None, aTA)
            TaMarker(posToDropTaAt, 15)
        except Exception:
            DebugMessage('anhCheats::DropTeamTa: ERROR!! %s' % aTA)

    return


taMarker = 'None'

def TaMarker(aPos, aTime):
    global taMarker
    DebugMessage('anhCheats::TaMarker %s ' % taMarker)
    if taMarker == 'None':
        return
    elif taMarker == 'Smoke':
        aModel = 'effects/supportweapons/markers/_test/testscene.mrb'
    elif taMarker == 'X':
        aModel = 'ui/Markers/Marker_Roundup/X_markTheSpot/X_markTheSpot.mrb'
    else:
        DebugMessage('anhCheats::TaMarker must be None, Smoke or X not = %s.' % aModel)
        return
    try:
        thePlayers[PLAYER_HUMAN].CreateGenericModel(aModel, aPos, aTime)
    except Exception:
        DebugMessage('anhCheats::TaMarker can not create TA marker model = %s.' % aModel)

    return


def SetTaMarker(aMarkerType):
    global taMarker
    DebugMessage('anhCheats::SetTaMarker %s ' % aMarkerType)
    if aMarkerType == None:
        taMarker = 'None'
    if aMarkerType == 'None':
        taMarker = 'None'
    if aMarkerType == 'Smoke':
        taMarker = 'Smoke'
    if aMarkerType == 'X':
        taMarker = 'X'
    return


def Test():
    SetTaMarker('X')
    DropTa('Artillery')


def _________Invulnerability_________():
    pass


anhInvulnerability = False
reactInvulnerabilityUnitCreated = None

def InvulnerabilityUnitCreated():
    aUnitId = serverimports.theReactions.myEventData[0]
    unit = wic.game.Units[aUnitId]
    if unit.Owner.Id == PLAYER_HUMAN:
        unit.SetInvulnerable(True)


def ToggleInvulnerability():
    global anhInvulnerability
    global reactInvulnerabilityUnitCreated
    if anhInvulnerability:
        DebugMessage('anhCheats::ToggleInvulnerability: Deactivate Invulnerability')
        anhInvulnerability = False
        MakeAllUnitsInvulnerable(False)
        reactInvulnerabilityUnitCreated.myRepeating = False
        RemoveReaction(reactInvulnerabilityUnitCreated)
    else:
        DebugMessage('anhCheats::ToggleInvulnerability: Activate Invulnerability')
        anhInvulnerability = True
        MakeAllUnitsInvulnerable(True)
        reactInvulnerabilityUnitCreated = RE_OnCustomEvent('UnitCreated', Action(InvulnerabilityUnitCreated))
        reactInvulnerabilityUnitCreated.myRepeating = True


def _________LOS_________():
    pass


anhLos = None

def ToggleLos():
    global anhLos
    DebugMessage('anhCheats::ToggleLos')
    if anhLos == None:
        anhLosAdd()
    else:
        anhLosRemove()
    return


def anhLosAdd():
    global anhLos
    if anhLos == None:
        anhLos = LOSCircle(Position(750, 10, 750), 1500)
    return


def anhLosRemove():
    global anhLos
    if anhLos != None:
        anhLos.Remove()
        anhLos = None
    return


def _________Help_Functions_________():
    pass


def GetUnitType(aUnitType, aTeam=None):
    if aTeam == None:
        aTeam = thePlayers[PLAYER_HUMAN].myTeam
    elif isinstance(aTeam, str):
        aTeam = TeamNameToId(aTeam)
    unitTypeToCreate = None
    if aTeam == TEAM_USA:
        if aUnitType in unitTypesUs:
            unitTypeToCreate = unitTypesUs[aUnitType]
    elif aTeam == TEAM_USSR:
        if aUnitType in unitTypesUssr:
            unitTypeToCreate = unitTypesUssr[aUnitType]
    elif aTeam == TEAM_NATO:
        if aUnitType in unitTypesUssr:
            unitTypeToCreate = unitTypesNato[aUnitType]
    if not unitTypeToCreate:
        unitTypeToCreate = aUnitType
    DebugMessage('anhCheats::GetUnitType aUnitType %s return %s' % (aUnitType, unitTypeToCreate))
    return unitTypeToCreate


def GetTaType(aTaType, aTeam=None):
    if aTeam == None:
        aTeam = thePlayers[PLAYER_HUMAN].myTeam
    elif isinstance(aTeam, str):
        aTeam = TeamNameToId(aTeam)
    taToUse = None
    if aTeam == TEAM_USA:
        if aTaType in taTypesUs:
            taToUse = taTypesUs[aTaType]
    elif aTeam == TEAM_USSR:
        if aTaType in taTypesUssr:
            taToUse = taTypesUssr[aTaType]
    elif aTeam == TEAM_NATO:
        if aTaType in taTypesNato:
            taToUse = taTypesNato[aTaType]
    if not taToUse:
        taToUse = aTaType
    DebugMessage('anhCheats::GetTaType aUnitType %s return %s' % (aTaType, taToUse))
    return taToUse


def TeamNameToId(aTeamName):
    DebugMessage('anhCheats::TeamNameToId')
    teamId = thePlayers[1].myTeam
    if aTeamName == 'US' or aTeamName == 'USA':
        teamId = TEAM_USA
    elif aTeamName == 'USSR':
        teamId = TEAM_USSR
    elif aTeamName == 'NATO':
        teamId = TEAM_NATO
    elif aTeamName == 'NEUTRAL':
        teamId = TEAM_NEUTRAL
    return teamId


from wic.common.math import Vector3

def GetVector3(aPos):
    DebugMessage('anhCheats::GetVector3')
    return Vector3(aPos.myX, aPos.myY, aPos.myZ)


def _________SETUP_________():
    pass


unitTypesUs = {}
unitTypesUssr = {}
unitTypesNato = {}

def SetupUnitTypes():
    DebugMessage('anhCheats::SetupUnitTypes')
    unitTypesUs['US_DDG87'] = 'US_DDG87'
    unitTypesUs['US_M60A3'] = 'US_M60A3'
    unitTypesUs['US_Tank_Abrahms'] = 'US_Tank_Abrahms'
    unitTypesUs['US_M1A2_Abrams'] = 'US_M1A2_Abrams'
    unitTypesUs['NATO_Leopard2A6'] = 'NATO_Leopard2A6'
    unitTypesUs['US_M88A1_Arv'] = 'US_M88A1_Arv'
    unitTypesUs['US_Stryker_TOW'] = 'US_Stryker_TOW'
    unitTypesUs['US_Bradley_APC'] = 'US_Bradley_APC'
    unitTypesUs['US_Stryker_ICV'] = 'US_Stryker_ICV'
    unitTypesUs['US_AAVP7A1'] = 'US_AAVP7A1'
    unitTypesUs['US_HUMWEE'] = 'US_HUMWEE'
    unitTypesUs['US_MATV'] = 'US_MATV'
    unitTypesUs['US_M270'] = 'US_M270'
    unitTypesUs['US_M142'] = 'US_M142'
    unitTypesUs['ROK_K9'] = 'ROK_K9'
    unitTypesUs['US_CM_Launcher'] = 'US_CM_Launcher'
    unitTypesUs['US_LAV_AD'] = 'US_LAV_AD'
    unitTypesUs['US_M1097_Avenger'] = 'US_M1097_Avenger'
    unitTypesUs['US_CRAM'] = 'US_CRAM'
    unitTypesUs['US_MIM104_Patriot'] = 'US_MIM104_Patriot'
    unitTypesUs['US_MIM104_Patriot_AIC'] = 'US_MIM104_Patriot_AIC'
    unitTypesUs['US_MIM104_Patriot_PAC2'] = 'US_MIM104_Patriot_PAC2'
    unitTypesUs['US_MIM104_Patriot_PAC3'] = 'US_MIM104_Patriot_PAC3'
    unitTypesUs['US_M902_PAC3x16'] = 'US_M902_PAC3x16'
    unitTypesUs['US_M903_MSE'] = 'US_M903_MSE'
    unitTypesUs['US_BMDS_RADAR'] = 'US_BMDS_RADAR'
    unitTypesUs['NATO_MEADS_MFCR'] = 'NATO_MEADS_MFCR'
    unitTypesUs['US_IFPC_MML'] = 'US_IFPC_MML'
    unitTypesUs['US_RADAR_AIC'] = 'US_RADAR_AIC'
    unitTypesUs['US_TPQ53'] = 'US_TPQ53'
    unitTypesUs['IL_IronDome_TEL'] = 'IL_IronDome_TEL'
    unitTypesUs['IL_Spike_NLOS'] = 'IL_Spike_NLOS'
    unitTypesUs['US_FARP'] = 'US_FARP'
    unitTypesUs['US_AH64E_Apache'] = 'US_AH64E_Apache'
    unitTypesUs['US_AH_Apache_Longbow'] = 'US_AH_Apache_Longbow'
    unitTypesUs['US_AH_Apache_Longbow_Charlie'] = 'US_AH_Apache_Longbow_Charlie'
    unitTypesUs['US_AH1_Super_Cobra'] = 'US_AH1_Super_Cobra'
    unitTypesUs['US_Blackhawk_UH'] = 'US_Blackhawk_UH'
    unitTypesUs['US_AIC_HVAIR'] = 'US_AIC_HVAIR'
    unitTypesUs['US_MQ8B'] = 'US_MQ8B'
    unitTypesUs['US_Squad_Infantry'] = 'US_Squad_Infantry'
    unitTypesUs['US_Squad_Mechanized'] = 'US_Squad_Mechanized'
    unitTypesUs['US_Squad_FireTeam'] = 'US_Squad_FireTeam'
    unitTypesUs['US_INF_FT_Medic'] = 'US_INF_FT_Medic'
    unitTypesUs['US_Squad_Airborne'] = 'US_Squad_Airborne'
    unitTypesUs['US_INF_ARMY_MG'] = 'US_INF_ARMY_MG'
    unitTypesUs['US_INF_FT_MG'] = 'US_INF_FT_MG'
    unitTypesUs['US_INF_FT_HMG'] = 'US_INF_FT_HMG'
    unitTypesUs['US_INF_FT_Rifleman'] = 'US_INF_FT_Rifleman'
    unitTypesUs['US_INF_USMC_RF'] = 'US_INF_USMC_RF'
    unitTypesUs['US_Javelin_Soldier'] = 'US_Javelin_Soldier'
    unitTypesUs['US_Javelin_Soldier_AIC'] = 'US_Javelin_Soldier_AIC'
    unitTypesUs['US_AA_Infantry'] = 'US_AA_Infantry'
    unitTypesUs['US_Squad_JTAC'] = 'US_Squad_JTAC'
    unitTypesUs['US_Squad_Mortar'] = 'US_Squad_Mortar'
    unitTypesUs['US_AA_Infantry_AIC'] = 'US_AA_Infantry_AIC'
    unitTypesUs['US_Stryker_ICV_AIC'] = 'US_Stryker_ICV_AIC'
    unitTypesUs['US_M-939_Truck'] = 'US_M-939_Truck'
    unitTypesUs['US_fortification_machinegun'] = 'US_fortification_machinegun'
    unitTypesUs['US_fortification_antitank'] = 'US_fortification_antitank'
    unitTypesUs['US_fortification_antiair'] = 'US_fortification_antiair'
    unitTypesUssr['RU_T90'] = 'RU_T90'
    unitTypesUssr['RU_T80U_Human'] = 'RU_T80U_Human'
    unitTypesUssr['RU_T80U'] = 'RU_T80U'
    unitTypesUssr['USSR_T62'] = 'USSR_T62'
    unitTypesUssr['RU_BMP3M'] = 'RU_BMP3M'
    unitTypesUssr['USSR_Bmp_3'] = 'USSR_Bmp_3'
    unitTypesUssr['USSR_Btr80'] = 'USSR_Btr80'
    unitTypesUssr['RU_SprutSD'] = 'RU_SprutSD'
    unitTypesUssr['RU_64N6'] = 'RU_64N6'
    unitTypesUssr['RU_76N6'] = 'RU_76N6'
    unitTypesUssr['RU_S300'] = 'RU_S300'
    unitTypesUssr['USSR_S300_AIC'] = 'USSR_S300_AIC'
    unitTypesUssr['RU_30N6_AIC'] = 'RU_30N6_AIC'
    unitTypesUssr['RU_64N6_AIC'] = 'RU_64N6_AIC'
    unitTypesUssr['RU_76N6_AIC'] = 'RU_76N6_AIC'
    unitTypesUssr['RU_S300_48N6E'] = 'RU_S300_48N6E'
    unitTypesUssr['RU_SA22_Pantsir'] = 'RU_SA22_Pantsir'
    unitTypesUssr['RU_SA15_Tor_M1'] = 'RU_SA15_Tor_M1'
    unitTypesUssr['USSR_SA13_Gopher'] = 'USSR_SA13_Gopher'
    unitTypesUssr['USSR_9k58_Smerch'] = 'USSR_9k58_Smerch'
    unitTypesUssr['USSR_ZSU_Shilka'] = 'USSR_ZSU_Shilka'
    unitTypesUssr['RU_BM21'] = 'RU_BM21'
    unitTypesUssr['USSR_2S7_Pion'] = 'USSR_2S7_Pion'
    unitTypesUssr['USSR_VT55'] = 'USSR_VT55'
    unitTypesUssr['RU_KornetD'] = 'RU_KornetD'
    unitTypesUssr['USSR_UAZ469'] = 'USSR_UAZ469'
    unitTypesUssr['USSR_Ural_4320'] = 'USSR_Ural_4320'
    unitTypesUssr['RU_FARP'] = 'RU_FARP'
    unitTypesUssr['RU_Mi28N_Havoc_Charlie'] = 'RU_Mi28N_Havoc_Charlie'
    unitTypesUssr['RU_Mi28N_Havoc'] = 'RU_Mi28N_Havoc'
    unitTypesUssr['USSR_AH_MI24'] = 'USSR_AH_MI24'
    unitTypesUssr['USSR_AH_MI24_AI'] = 'USSR_AH_MI24_AI'
    unitTypesUssr['USSR_Mi8_Hip'] = 'USSR_Mi8_Hip'
    unitTypesUssr['USSR_Ka50_BlackShark'] = 'USSR_Ka50_BlackShark'
    unitTypesUssr['US_CH53E_SuperStallion'] = 'US_CH53E_SuperStallion'
    unitTypesUssr['USSR_Mi26'] = 'USSR_Mi26'
    unitTypesUssr['RU_9K79_Tochka'] = 'RU_9K79_Tochka'
    unitTypesUssr['RU_9K79_Tochka_Nuke'] = 'RU_9K79_Tochka_Nuke'
    unitTypesUssr['RU_9K720_Iskander'] = 'RU_9K720_Iskander'
    unitTypesUssr['RU_CM_Launcher'] = 'RU_CM_Launcher'
    unitTypesUssr['RU_P800'] = 'RU_P800'
    unitTypesUssr['RU_INF_FT_MG'] = 'RU_INF_FT_MG'
    unitTypesUssr['RU_INF_FT_Medic'] = 'RU_INF_FT_Medic'
    unitTypesUssr['RU_INF_FT_HMG'] = 'RU_INF_FT_HMG'
    unitTypesUssr['RU_INF_FT_Grenadier'] = 'RU_INF_FT_Grenadier'
    unitTypesUssr['RU_INF_ARMY_Rifleman'] = 'RU_INF_ARMY_Rifleman'
    unitTypesUssr['USSR_Marine_Copy_NoScore'] = 'USSR_Marine_Copy_NoScore'
    unitTypesUssr['USSR_AA_Infantry'] = 'USSR_AA_Infantry'
    unitTypesUssr['RU_Metis_M_Soldier'] = 'RU_Metis_M_Soldier'
    unitTypesUssr['RU_Squad_Mechanized_Human'] = 'RU_Squad_Mechanized_Human'
    unitTypesUssr['USSR_Squad_Mechanized'] = 'USSR_Squad_Mechanized'
    unitTypesUssr['USSR_Squad_Infantry'] = 'USSR_Squad_Infantry'
    unitTypesUssr['RU_Squad_FireTeam'] = 'RU_Squad_FireTeam'
    unitTypesUssr['USSR_Squad_Airborne'] = 'USSR_Squad_Airborne'
    unitTypesUssr['RU_FAC'] = 'RU_FAC'
    unitTypesUssr['RU_Squad_Mortar'] = 'RU_Squad_Mortar'
    unitTypesUssr['RU_BMP2_AIC'] = 'RU_BMP2_AIC'
    unitTypesUssr['USSR_fortification_machinegun'] = 'USSR_fortification_machinegun'
    unitTypesUssr['USSR_fortification_antitank'] = 'USSR_fortification_antitank'
    unitTypesUssr['USSR_fortification_antiair'] = 'USSR_fortification_antiair'
    unitTypesNato['TEST_F22'] = 'TEST_F22'
    unitTypesNato['TEST_Su27'] = 'TEST_Su27'
    unitTypesNato['TEST_A10'] = 'TEST_A10'
    unitTypesNato['OPFOR_Zelzal'] = 'OPFOR_Zelzal'
    unitTypesNato['OPFOR_Shahab'] = 'OPFOR_Shahab'
    unitTypesNato['OPFOR_Hwasong7'] = 'OPFOR_Hwasong7'
    unitTypesNato['NATO_fortification_machinegun'] = 'NATO_fortification_machinegun'
    unitTypesNato['NATO_fortification_antitank'] = 'NATO_fortification_antitank'
    unitTypesNato['NATO_fortification_antiair'] = 'NATO_fortification_antiair'


taTypesUs = {}
taTypesUssr = {}
taTypesNato = {}

def SetupTATypes():
    DebugMessage('anhCheats::SetupTATypes')
    taTypesUs['RadarScan_US'] = 'RadarScan_US'
    taTypesUs['Paratrooper_US'] = 'Paratrooper_US'
    taTypesUs['Repair_Jeep_US'] = 'Repair_Jeep_US'
    taTypesUs['Light_Tank_US'] = 'Light_Tank_US'
    taTypesUs['BridgeRepairer_US'] = 'BridgeRepairer_US'
    taTypesUs['Napalmstrike_US'] = 'Napalmstrike_US'
    taTypesUs['Tankbuster_US'] = 'Tankbuster_US'
    taTypesUs['LightArtilleryBarrage_US'] = 'LightArtilleryBarrage_US'
    taTypesUs['Airstrike_US'] = 'Airstrike_US'
    taTypesUs['ClusterBomb_US'] = 'ClusterBomb_US'
    taTypesUs['DaisyCutter_US'] = 'DaisyCutter_US'
    taTypesUs['CarpetBombing_US'] = 'CarpetBombing_US'
    taTypesUs['TacticalNuke_US'] = 'TacticalNuke_US'
    taTypesUs['CM_US'] = 'CM_US'
    taTypesUs['BallisticLauncher_US'] = 'BallisticLauncher_US'
    taTypesUs['Child_MOAB_USA_Phase1'] = 'Child_MOAB_USA_Phase1'
    taTypesUs['MOAB_US'] = 'MOAB_US'
    taTypesUs['FAC_US'] = 'FAC_US'
    taTypesUs['Child_Tankbuster_US_Phase2'] = 'Child_Tankbuster_US_Phase2'
    taTypesUs['Child_Tankbuster_US_Localized_Phase1'] = 'Child_Tankbuster_US_Localized_Phase1'
    taTypesUs['Child_Tankbuster_US_Localized_Phase2'] = 'Child_Tankbuster_US_Localized_Phase2'
    taTypesUs['CHILD_SFW_P1_US'] = 'CHILD_SFW_P1_US'
    taTypesUs['CHILD_SFW_P2_US'] = 'CHILD_SFW_P2_US'
    taTypesUs['CHILD_AntiAirstrike_US_P1'] = 'CHILD_AntiAirstrike_US_P1'
    taTypesUs['CIWS_US'] = 'CIWS_US'
    taTypesUs['Stinger_US'] = 'Stinger_US'
    taTypesUs['NLOS_US'] = 'NLOS_US'
    taTypesUs['TPQ53_US'] = 'TPQ53_US'
    taTypesUs['Nuke_CM_US'] = 'Nuke_CM_US'
    taTypesUs['PAC3_US'] = 'PAC3_US'
    taTypesUs['MSE_US'] = 'MSE_US'
    taTypesUssr['RadarScan_USSR'] = 'RadarScan_USSR'
    taTypesUssr['Paratrooper_USSR'] = 'Paratrooper_USSR'
    taTypesUssr['Repair_Jeep_USSR'] = 'Repair_Jeep_USSR'
    taTypesUssr['Light_Tank_USSR'] = 'Light_Tank_USSR'
    taTypesUssr['BridgeRepairer_USSR'] = 'BridgeRepairer_USSR'
    taTypesUssr['Napalmstrike_USSR'] = 'Napalmstrike_USSR'
    taTypesUssr['Tankbuster_USSR'] = 'Tankbuster_USSR'
    taTypesUssr['OPFOR_TBM_RU'] = 'OPFOR_TBM_RU'
    taTypesUssr['TBM_RU'] = 'TBM_RU'
    taTypesUssr['CM_RU'] = 'CM_RU'
    taTypesUssr['Oniks_RU'] = 'Oniks_RU'
    taTypesUssr['Airstrike_USSR'] = 'Airstrike_USSR'
    taTypesUssr['LightArtilleryBarrage_USSR'] = 'LightArtilleryBarrage_USSR'
    taTypesUssr['DaisyCutter_USSR'] = 'DaisyCutter_USSR'
    taTypesUssr['CarpetBombing_USSR'] = 'CarpetBombing_USSR'
    taTypesUssr['ClusterBomb_USSR'] = 'ClusterBomb_USSR'
    taTypesUssr['TacticalNuke_USSR'] = 'TacticalNuke_USSR'
    taTypesUssr['Iskander_RU'] = 'Iskander_RU'
    taTypesUssr['Incendiary_Bomb_USSR'] = 'Incendiary_Bomb_USSR'
    taTypesUssr['FAC_RU'] = 'FAC_RU'
    taTypesUssr['Child_FOAB_USSR_Phase2'] = 'Child_FOAB_USSR_Phase2'
    taTypesUssr['Child_FOAB_USSR_Phase3'] = 'Child_FOAB_USSR_Phase3'
    taTypesUssr['TOR_RU'] = 'TOR_RU'
    taTypesUssr['MANPAD_RU'] = 'MANPAD_RU'
    taTypesUssr['OPFOR_MRBM_RU'] = 'OPFOR_MRBM_RU'
    taTypesUssr['Nuke_TBM_RU'] = 'Nuke_TBM_RU'
    taTypesUssr['DPRK_NUKE_MRBM'] = 'DPRK_NUKE_MRBM'


SetupUnitTypes()
SetupTATypes()