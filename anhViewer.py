# Modded by Akab0b (https://github.com/AkaBobur/anhCheats)
# uncompyle6 version 3.9.0
# Python bytecode version base 2.4 (62061)
# Decompiled from: Python 3.8.10 (default, Nov 22 2023, 10:22:35) 
# [GCC 9.4.0]
# Embedded file name: ./python/anhViewer.py
# Compiled at: 1993-06-18 08:01:19
from serverimports import *
import anhCheats
KEY_NONE = 0
KEY_UP = 200
KEY_DOWN = 208
KEY_LEFT = 203
KEY_RIGHT = 205
KEY_ENTER = 28
KEY_PAGEUP = 201
KEY_PAGEDOWN = 209
KEY_HOME = 199
MOUSE_LBUTTON = 0
MOUSE_RBUTTON = 1
MOUSE_MBUTTON = 2
READ_LINE_SIZE = 256
DEFAULT_COLOR = 3407718
MARKED_COLOR = 16766720
SCREEN_MARKER_COLOR = 15601937
HEADLINE_COLOR = 11599872
TEXT_HEIGHT = 0.015
HEADLINE_HEIGHT = 0.02
DEFAULT_REMOVE_DELAY = 4.0
startPosition = Position(0.02, 0.1, 0.0)
currentPositionX = 0.0
currentPositionY = 0.0
headLinePositionX = 0.005
expansionWidth = 0.015
isActive = False
theEntries = []
theExpanded = []
currentLevel = 0
currentEntry = 0
currentPrintOffset = 0
theCommands = []
theWatches = []
theStrings = []
doRender = True
theEditedAreas = []
theEditedCommandpoints = []
selectedArea = GenericValue(None)
mouseStartPosX = 0.021263
mouseStartPosY = 0.051154 * 2
mouseTextWidth = 0.2
mouseTextHeight = 0.015
cursorPosLeft = None
cursorPosRight = None
leftMouseDown = False
rightMouseDown = False
nextStepDown = 0.0
nextStepUp = 0.0
firstStepDown = True
firstStepUp = True
lastMousePressedTime = 0.0
mouseSens = 0.08
showSystemInfo = GenericValue(True)
showAreaEditor = GenericValue(True)
showLOS = GenericValue(True)
showInvulnerability = GenericValue(True)
showUnitCheats = GenericValue(True)
showSelectedUnit = GenericValue(True)
showCreateUnit = GenericValue(True)
createUnitsTeam = None
dropTaTeam = None
lastSelectedUnit = None
theSettings = {'showSystemInfo': showSystemInfo, 'showLOS': showLOS, 'showInvulnerability': showInvulnerability, 'showUnitCheats': showUnitCheats, 'showSelectedUnit': showSelectedUnit, 'showCreateUnit': showCreateUnit, 'showAreaEditor': showAreaEditor}
reactUpdate = None
PLAYER1 = 0
PLAYER = 255

def Toggle():
    global isActive
    DebugMessage('anhViewer::Toggle')
    if isActive:
        Deactivate()
    else:
        Activate()


def Activate():
    global currentEntry
    global isActive
    global reactUpdate
    DebugMessage('anhViewer::Activate')
    import serverimports as si
    isActive = True
    theExpanded = []
    RemoveReaction(reactUpdate)
    RemoveReactionFromPrimary(reactUpdate)
    currentEntry = 0
    import clientimports as ci
    reactUpdate = ci.RE_OnCustomEvent('Update', Action(Update))
    reactUpdate.myRepeating = True
    RE_OnSystemSwitched(Action(Activate))


def Deactivate():
    global currentEntry
    global isActive
    global reactUpdate
    global theExpanded
    isActive = False
    theExpanded = []
    reactUpdate.myRepeating = False
    RemoveReaction(reactUpdate)
    reactUpdate = None
    currentEntry = 0
    return


class Entry(object):
    __module__ = __name__
    myValue = ''
    myIsExpanded = False
    myLevel = 0
    myUniqueString = ''
    myInfo = -242
    myScreenPosition = None
    myScreenRadius = 0.0
    myScreenPositionList = []
    myScreenRadiusList = []
    myScreenNameList = []
    myOnClickActions = []
    myInfoGetFunction = None

    def __init__(self, aValue, aInfo=-242):
        global currentLevel
        self.myInfo = aInfo
        self.myValue = aValue
        self.myIsExpanded = False
        self.myLevel = currentLevel
        self.myUniqueString = ''
        self.myScreenPosition = None
        self.myScreenRadius = 0.0
        self.myOnClickActions = []
        self.myOnClickActionsEx = []
        self.myInfoGetFunction = None
        self.mySetFunction = None
        self.mySetIncrData = None
        self.mySetDecrData = None
        self.myOnSelectedActions = []
        self.myOnSelectionLostActions = []
        self.myScreenPositionList = []
        self.myScreenRadiusList = []
        self.myScreenNameList = []
        self.myMoveToExPosition = None
        self.myMoveToExLookAt = None
        return

    def GetText(self):
        if self.myInfo == -242:
            return self.myValue
        elif isinstance(self.myInfo, int):
            return '%s(%d)' % (self.myValue, self.myInfo)
        elif isinstance(self.myInfo, float):
            return '%s(%.02f)' % (self.myValue, self.myInfo)
        else:
            return '%s(%s)' % (self.myValue, self.myInfo)

    def OnRightClick(self):
        if len(self.myOnClickActionsEx) > 0:
            try:
                self.myOnClickActionsEx[0](self.myOnClickActionsEx[1].Execute())
            except Exception:
                pass

        if len(self.myOnClickActions) == 0:
            return
        for act in self.myOnClickActions:
            act.Execute()

        return

    def OnKeyRight(self):
        if self.mySetFunction:
            self.mySetFunction(self.mySetIncrData)

    def OnKeyLeft(self):
        if self.mySetFunction:
            self.mySetFunction(self.mySetDecrData)

    def OnSelected(self):
        for act in self.myOnSelectedActions:
            act.Execute()

    def OnSelectionLost(self):
        for act in self.myOnSelectionLostActions:
            act.Execute()

    def AddMoveToAction(self):
        movePos = GetCopy(self.myScreenPosition)
        movePos.myY += 64
        movePos.myX += 64
        movePos.myZ += 64
        lookAtPos = GetCopy(self.myScreenPosition)
        self.myOnClickActions.append(Action(thePlayers[1].SetCameraPosition, movePos, lookAtPos))

    def AddMoveToActionEx(self):
        if not self.myMoveToExPosition or not self.myMoveToExLookAt:
            return
        movePos = self.myMoveToExPosition
        lookAtPos = self.myMoveToExLookAt
        self.myOnClickActions.append(Action(thePlayers[1].SetCameraPosition, movePos, lookAtPos))
        return


class Expanded(object):
    __module__ = __name__
    myValue = ''
    myIsExpanded = False

    def __init__(self, aValue, aIsExpanded=True):
        self.myValue = aValue
        self.myIsExpanded = aIsExpanded

    def __cmp__(self, other):
        if self.myValue == other:
            return 0
        else:
            return 1


def IsExpanded(aEntry):
    global theEntries
    if aEntry + 1 >= len(theEntries):
        return False
    if theEntries[aEntry].myLevel >= theEntries[aEntry + 1].myLevel:
        return False
    return theEntries[aEntry].myIsExpanded


def UpdateEntries():
    global createUnitsTeam
    global currentEntry
    global currentLevel
    global dropTaTeam
    global theEntries
    import serverimports as si, wicp, wic.common.math as math
    if currentEntry < len(theEntries):
        currentEntryStr = CalculateUniqueString(currentEntry)
    else:
        currentEntryStr = ''
    theEntries = []
    currentLevel = 0
    mouse_pos = wicp.MouseToWorld()
    theEntries.append(Entry('EX Mouse Position: <#cf0>%s</>' % mouse_pos))
    theEntries.append(Entry('<<Modded by AKA_BOBUR>>'))
    theEntries.append(Entry(' +::MW Mod CHEATS::+ + '))
    currentLevel += 1
    AddEntry('Toggle LOS', Action(anhCheats.ToggleLos), IsLOSToggle())
    AddEntry('Toggle Invulnerability', Action(anhCheats.ToggleInvulnerability), IsInvulnerabilityToggle())
    if showUnitCheats.Get():
        AddEntry('Unit Cheats')
        currentLevel += 1
        if showSelectedUnit.Get():
            theEntries.append(Entry('Selected Units'))
            currentLevel += 1
            AddEntry('KILL units', Action(anhCheats.KillUnits))
            AddEntry('HEAL units', Action(anhCheats.HealUnits))
            AddEntry('MAKE ^Elite', Action(anhCheats.MakeEliteUnits))
            theEntries.append(Entry('Change Team'))
            currentLevel += 1
            AddEntry('Team US', Action(anhCheats.SetTeamOnUnits, TEAM_USA))
            AddEntry('Team NATO', Action(anhCheats.SetTeamOnUnits, TEAM_NATO))
            AddEntry('Team USSR', Action(anhCheats.SetTeamOnUnits, TEAM_USSR))
            AddEntry('Team Neutral', Action(anhCheats.SetTeamOnUnits, TEAM_NEUTRAL))
            currentLevel -= 1
            theEntries.append(Entry('Change Owner'))
            currentLevel += 1
            AddEntry('Human Player', Action(anhCheats.SetOwnerOnUnits, PLAYER1))
            AddEntry('AIBot Player', Action(anhCheats.SetOwnerOnUnits, PLAYER))
            currentLevel -= 1
            currentLevel -= 1
        if showCreateUnit.Get():
            theEntries.append(Entry('Create Unit'))
            currentLevel += 1
            theEntries.append(Entry('Set Team'))
            currentLevel += 1
            AddEntry('Players Team', Action(SetCreateTeam, None), IsTeam(None))
            AddEntry('Team USA', Action(SetCreateTeam, TEAM_USA), IsTeam(TEAM_USA))
            AddEntry('Team NATO', Action(SetCreateTeam, TEAM_NATO), IsTeam(TEAM_NATO))
            AddEntry('Team USSR', Action(SetCreateTeam, TEAM_USSR), IsTeam(TEAM_USSR))
            currentLevel -= 1
            theEntries.append(Entry('USA Units'))
            currentLevel += 1
            theEntries.append(Entry('USA TANK LIGHT Units'))
            currentLevel += 1
            AddEntry('US_M60A3', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M60A3'))
            AddEntry('US_Tank_Abrahms', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Tank_Abrahms'))
            AddEntry('US_M1A2_Abrams', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M1A2_Abrams'))
            AddEntry('NATO_Leopard2A6', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'NATO_Leopard2A6'))
            AddEntry('US_M88A1_Arv', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M88A1_Arv'))
            AddEntry('US_Stryker_TOW', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Stryker_TOW'))
            AddEntry('US_Bradley_APC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Bradley_APC'))
            AddEntry('US_Stryker_ICV', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Stryker_ICV'))
            AddEntry('US_AAVP7A1', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AAVP7A1'))
            AddEntry('US_HUMWEE', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_HUMWEE'))
            AddEntry('US_MATV', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MATV'))
            AddEntry('US_M-939_Truck', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M-939_Truck'))
            currentLevel -= 1
            theEntries.append(Entry('USA INFANTRY Units'))
            currentLevel += 1
            AddEntry('US_Squad_Infantry', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_Infantry'))
            AddEntry('US_Squad_Mechanized', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_Mechanized'))
            AddEntry('US_Squad_FireTeam', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_FireTeam'))
            AddEntry('US_INF_FT_Medic', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_FT_Medic'))
            AddEntry('US_Squad_Airborne', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_Airborne'))
            AddEntry('US_INF_ARMY_MG', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_ARMY_MG'))
            AddEntry('US_INF_FT_MG', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_FT_MG'))
            AddEntry('US_INF_FT_HMG', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_FT_HMG'))
            AddEntry('US_INF_FT_Rifleman', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_FT_Rifleman'))
            AddEntry('US_INF_USMC_RF', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_INF_USMC_RF'))
            AddEntry('US_Javelin_Soldier', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Javelin_Soldier'))
            AddEntry('US_Javelin_Soldier_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Javelin_Soldier_AIC'))
            AddEntry('US_AA_Infantry', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AA_Infantry'))
            AddEntry('US_Squad_JTAC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_JTAC'))
            AddEntry('US_Squad_Mortar', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Squad_Mortar'))
            AddEntry('US_AA_Infantry_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AA_Infantry_AIC'))
            AddEntry('US_Stryker_ICV_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Stryker_ICV_AIC'))
            AddEntry('US_fortification_machinegun', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_fortification_machinegun'))
            AddEntry('US_fortification_antitank', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_fortification_antitank'))
            AddEntry('US_fortification_antiair', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_fortification_antiair'))
            currentLevel -= 1
            theEntries.append(Entry('USA ARTILLERY Units'))
            currentLevel += 1
            AddEntry('US_FARP', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_FARP'))
            AddEntry('US_DDG87', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_DDG87'))
            AddEntry('US_M270', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M270'))
            AddEntry('US_M142', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M142'))
            AddEntry('ROK_K9', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'ROK_K9'))
            AddEntry('IL_Spike_NLOS', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'IL_Spike_NLOS'))
            AddEntry('US_CM_Launcher', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_CM_Launcher'))
            currentLevel -= 1
            theEntries.append(Entry('USA ANTIAIR Units'))
            currentLevel += 1
            AddEntry('US_LAV_AD', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_LAV_AD'))
            AddEntry('US_M1097_Avenger', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M1097_Avenger'))
            AddEntry('US_CRAM', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_CRAM'))
            AddEntry('US_IFPC_MML', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_IFPC_MML'))
            currentLevel -= 1
            theEntries.append(Entry('USA AIRDEFENSE Units'))
            currentLevel += 1
            AddEntry('US_MIM104_Patriot', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MIM104_Patriot'))
            AddEntry('US_MIM104_Patriot_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MIM104_Patriot_AIC'))
            AddEntry('US_MIM104_Patriot_PAC2', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MIM104_Patriot_PAC2'))
            AddEntry('US_MIM104_Patriot_PAC3', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MIM104_Patriot_PAC3'))
            AddEntry('US_M902_PAC3x16', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M902_PAC3x16'))
            AddEntry('US_M903_MSE', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_M903_MSE'))
            AddEntry('US_BMDS_RADAR', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_BMDS_RADAR'))
            AddEntry('NATO_MEADS_MFCR', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'NATO_MEADS_MFCR'))
            AddEntry('US_RADAR_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_RADAR_AIC'))
            AddEntry('US_TPQ53', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_TPQ53'))
            AddEntry('IL_IronDome_TEL', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'IL_IronDome_TEL'))
            currentLevel -= 1
            theEntries.append(Entry('USA HELI Units'))
            currentLevel += 1
            AddEntry('US_AH64E_Apache', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AH64E_Apache'))
            AddEntry('US_AH_Apache_Longbow', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AH_Apache_Longbow'))
            AddEntry('US_AH_Apache_Longbow_Charlie', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AH_Apache_Longbow_Charlie'))
            AddEntry('US_AH1_Super_Cobra', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AH1_Super_Cobra'))
            AddEntry('US_Blackhawk_UH', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_Blackhawk_UH'))
            AddEntry('US_AIC_HVAIR', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_AIC_HVAIR'))
            AddEntry('US_MQ8B', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_MQ8B'))
            currentLevel -= 1
            currentLevel -= 1
            theEntries.append(Entry('RUS Units'))
            currentLevel += 1
            theEntries.append(Entry('RUS TANK LIGHT Units'))
            currentLevel += 1
            AddEntry('RU_T90', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_T90'))
            AddEntry('RU_T80U_Human', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_T80U_Human'))
            AddEntry('RU_T80U', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_T80U'))
            AddEntry('USSR_T62', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_T62'))
            AddEntry('RU_BMP3M', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_BMP3M'))
            AddEntry('USSR_Bmp_3', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Bmp_3'))
            AddEntry('USSR_Btr80', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Btr80'))
            AddEntry('RU_SprutSD', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_SprutSD'))
            AddEntry('USSR_VT55', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_VT55'))
            AddEntry('RU_KornetD', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_KornetD'))
            AddEntry('USSR_UAZ469', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_UAZ469'))
            AddEntry('USSR_Ural_4320', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Ural_4320'))
            currentLevel -= 1
            theEntries.append(Entry('RUS INFANTRY Units'))
            currentLevel += 1
            AddEntry('RU_INF_FT_MG', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_INF_FT_MG'))
            AddEntry('RU_INF_FT_Medic', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_INF_FT_Medic'))
            AddEntry('RU_INF_FT_HMG', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_INF_FT_HMG'))
            AddEntry('RU_INF_FT_Grenadier', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_INF_FT_Grenadier'))
            AddEntry('RU_INF_ARMY_Rifleman', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_INF_ARMY_Rifleman'))
            AddEntry('USSR_Marine_Copy_NoScore', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Marine_Copy_NoScore'))
            AddEntry('USSR_AA_Infantry', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_AA_Infantry'))
            AddEntry('RU_Metis_M_Soldier', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Metis_M_Soldier'))
            AddEntry('RU_Squad_Mechanized_Human', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Squad_Mechanized_Human'))
            AddEntry('USSR_Squad_Mechanized', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Squad_Mechanized'))
            AddEntry('USSR_Squad_Infantry', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Squad_Infantry'))
            AddEntry('RU_Squad_FireTeam', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Squad_FireTeam'))
            AddEntry('USSR_Squad_Airborne', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Squad_Airborne'))
            AddEntry('RU_FAC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_FAC'))
            AddEntry('RU_Squad_Mortar', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Squad_Mortar'))
            AddEntry('RU_BMP2_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_BMP2_AIC'))
            AddEntry('USSR_fortification_machinegun', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_fortification_machinegun'))
            AddEntry('USSR_fortification_antitank', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_fortification_antitank'))
            AddEntry('USSR_fortification_antiair', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_fortification_antiair'))
            currentLevel -= 1
            theEntries.append(Entry('RUS ARTILLERY Units'))
            currentLevel += 1
            AddEntry('RU_FARP', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_FARP'))
            AddEntry('RU_BM21', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_BM21'))
            AddEntry('USSR_2S7_Pion', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_2S7_Pion'))
            AddEntry('USSR_9k58_Smerch', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_9k58_Smerch'))
            AddEntry('RU_9K79_Tochka', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_9K79_Tochka'))
            AddEntry('RU_9K79_Tochka_Nuke', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_9K79_Tochka_Nuke'))
            AddEntry('RU_9K720_Iskander', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_9K720_Iskander'))
            AddEntry('RU_CM_Launcher', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_CM_Launcher'))
            AddEntry('RU_P800', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_P800'))
            currentLevel -= 1
            theEntries.append(Entry('RUS ANTIAIR Units'))
            currentLevel += 1
            AddEntry('RU_SA22_Pantsir', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_SA22_Pantsir'))
            AddEntry('RU_SA15_Tor_M1', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_SA15_Tor_M1'))
            AddEntry('USSR_SA13_Gopher', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_SA13_Gopher'))
            AddEntry('USSR_ZSU_Shilka', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_ZSU_Shilka'))
            currentLevel -= 1
            theEntries.append(Entry('RUS AIRDEFENSE Units'))
            currentLevel += 1
            AddEntry('RU_64N6', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_64N6'))
            AddEntry('RU_76N6', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_76N6'))
            AddEntry('RU_S300', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_S300'))
            AddEntry('USSR_S300_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_S300_AIC'))
            AddEntry('RU_30N6_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_30N6_AIC'))
            AddEntry('RU_64N6_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_64N6_AIC'))
            AddEntry('RU_76N6_AIC', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_76N6_AIC'))
            AddEntry('RU_S300_48N6E', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_S300_48N6E'))
            currentLevel -= 1
            theEntries.append(Entry('RUS HELI Units'))
            currentLevel += 1
            AddEntry('RU_Mi28N_Havoc_Charlie', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Mi28N_Havoc_Charlie'))
            AddEntry('RU_Mi28N_Havoc', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'RU_Mi28N_Havoc'))
            AddEntry('USSR_AH_MI24', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_AH_MI24'))
            AddEntry('USSR_AH_MI24_AI', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_AH_MI24_AI'))
            AddEntry('USSR_Mi8_Hip', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Mi8_Hip'))
            AddEntry('USSR_Ka50_BlackShark', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Ka50_BlackShark'))
            AddEntry('US_CH53E_SuperStallion', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'US_CH53E_SuperStallion'))
            AddEntry('USSR_Mi26', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'USSR_Mi26'))
            currentLevel -= 1
            currentLevel -= 1
            theEntries.append(Entry('NATO Units'))
            currentLevel += 1
            theEntries.append(Entry('NATO INFANTRY Units'))
            currentLevel += 1
            AddEntry('NATO_fortification_machinegun', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'NATO_fortification_machinegun'))
            AddEntry('NATO_fortification_antitank', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'NATO_fortification_antitank'))
            AddEntry('NATO_fortification_antiair', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'NATO_fortification_antiair'))
            currentLevel -= 1
            theEntries.append(Entry('NATO ARTILLERY Units'))
            currentLevel += 1
            AddEntry('OPFOR_Zelzal', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'OPFOR_Zelzal'))
            AddEntry('OPFOR_Shahab', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'OPFOR_Shahab'))
            AddEntry('OPFOR_Hwasong7', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'OPFOR_Hwasong7'))
            currentLevel -= 1
            theEntries.append(Entry('NATO AIR Units'))
            currentLevel += 1
            AddEntry('TEST_F22', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'TEST_F22'))
            AddEntry('TEST_Su27', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'TEST_Su27'))
            AddEntry('TEST_A10', Action(anhCheats.CreateTeamUnits, createUnitsTeam, 'TEST_A10'))
            currentLevel -= 1
            currentLevel -= 1
            currentLevel -= 1
        theEntries.append(Entry('Add Units'))
        currentLevel += 1
        AddEntry('Add Reinforcement Points', Action(anhCheats.AddRP))
        AddEntry('Clear Reinforcement Menu', Action(anhCheats.RemoveAllUnits))
        AddEntry('::::::::::::::::::::::::')
        currentLevel -= 1
        currentLevel -= 1
        AddEntry('TA Cheats', None)
        currentLevel += 1
        AddEntry('Add TA', None)
        currentLevel += 1
        AddEntry('Add TA points', Action(anhCheats.AddTAPoints, 500))
        AddEntry('Clear TA Menu', Action(anhCheats.RemovaAllTa))
        AddEntry('::::::::::::::::::::::::')
        currentLevel -= 1
        AddEntry('Drop TA', None)
        currentLevel += 1
        AddEntry('Set TA from Team', None)
        currentLevel += 1
        AddEntry('Players Team', Action(SetDropTaTeam, None), IsDropTaTeam(None))
        AddEntry('Team USA', Action(SetDropTaTeam, TEAM_USA), IsDropTaTeam(TEAM_USA))
        AddEntry('Team NATO', Action(SetDropTaTeam, TEAM_NATO), IsDropTaTeam(TEAM_NATO))
        AddEntry('Team USSR', Action(SetDropTaTeam, TEAM_USSR), IsDropTaTeam(TEAM_USSR))
        currentLevel -= 1
        AddEntry('Show TA marker', None)
        currentLevel += 1
        AddEntry('None', Action(anhCheats.SetTaMarker, 'None'), IsTaMarkerOn('None'))
        AddEntry('Red smoke', Action(anhCheats.SetTaMarker, 'Smoke'), IsTaMarkerOn('Smoke'))
        AddEntry('X markTheSpot', Action(anhCheats.SetTaMarker, 'X'), IsTaMarkerOn('X'))
        currentLevel -= 1
        theEntries.append(Entry('USA TA'))
        currentLevel += 1
        theEntries.append(Entry('USA Reinforcements'))
        currentLevel += 1
        AddEntry('FAC_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'FAC_US'))
        AddEntry('Paratrooper_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Paratrooper_US'))
        AddEntry('Repair_Jeep_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Repair_Jeep_US'))
        AddEntry('Light_Tank_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Light_Tank_US'))
        AddEntry('CHILD_SFW_P1_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'CHILD_SFW_P1_US'))
        AddEntry('CHILD_SFW_P2_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'CHILD_SFW_P2_US'))
        AddEntry('CHILD_AntiAirstrike_US_P1', Action(anhCheats.DropTeamTa, dropTaTeam, 'CHILD_AntiAirstrike_US_P1'))
        AddEntry('CIWS_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'CIWS_US'))
        AddEntry('Stinger_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Stinger_US'))
        AddEntry('PAC3_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'PAC3_US'))
        AddEntry('MSE_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'MSE_US'))
        currentLevel -= 1
        theEntries.append(Entry('USA Air support'))
        currentLevel += 1
        AddEntry('RadarScan_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'RadarScan_US'))
        AddEntry('Airstrike_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Airstrike_US'))
        AddEntry('ClusterBomb_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'ClusterBomb_US'))
        AddEntry('DaisyCutter_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'DaisyCutter_US'))
        AddEntry('CarpetBombing_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'CarpetBombing_US'))
        AddEntry('BridgeRepairer_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'BridgeRepairer_US'))
        AddEntry('Napalmstrike_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Napalmstrike_US'))
        AddEntry('Tankbuster_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Tankbuster_US'))
        AddEntry('Child_Tankbuster_US_Phase2', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_Tankbuster_US_Phase2'))
        AddEntry('Child_Tankbuster_US_Localized_Phase1', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_Tankbuster_US_Localized_Phase1'))
        AddEntry('Child_Tankbuster_US_Localized_Phase2', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_Tankbuster_US_Localized_Phase2'))
        currentLevel -= 1
        theEntries.append(Entry('USA Artillery support'))
        currentLevel += 1
        AddEntry('LightArtilleryBarrage_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'LightArtilleryBarrage_US'))
        AddEntry('TacticalNuke_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'TacticalNuke_US'))
        AddEntry('CM_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'CM_US'))
        AddEntry('BallisticLauncher_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'BallisticLauncher_US'))
        AddEntry('Child_MOAB_USA_Phase1', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_MOAB_USA_Phase1'))
        AddEntry('MOAB_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'MOAB_US'))
        AddEntry('NLOS_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'NLOS_US'))
        AddEntry('TPQ53_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'TPQ53_US'))
        AddEntry('Nuke_CM_US', Action(anhCheats.DropTeamTa, dropTaTeam, 'Nuke_CM_US'))
        currentLevel -= 1
        currentLevel -= 1
        theEntries.append(Entry('RUS TA'))
        currentLevel += 1
        theEntries.append(Entry('RUS Reinforcements'))
        currentLevel += 1
        AddEntry('FAC_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'FAC_RU'))
        AddEntry('Paratrooper_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Paratrooper_USSR'))
        AddEntry('Repair_Jeep_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Repair_Jeep_USSR'))
        AddEntry('Light_Tank_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Light_Tank_USSR'))
        AddEntry('OPFOR_TBM_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'OPFOR_TBM_RU'))
        AddEntry('TBM_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'TBM_RU'))
        AddEntry('CM_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'CM_RU'))
        AddEntry('Oniks_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'Oniks_RU'))
        AddEntry('Iskander_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'Iskander_RU'))
        currentLevel -= 1
        theEntries.append(Entry('RUS Air support'))
        currentLevel += 1
        AddEntry('RadarScan_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'RadarScan_USSR'))
        AddEntry('Airstrike_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Airstrike_USSR'))
        AddEntry('Incendiary_Bomb_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Incendiary_Bomb_USSR'))
        AddEntry('DaisyCutter_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'DaisyCutter_USSR'))
        AddEntry('CarpetBombing_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'CarpetBombing_USSR'))
        AddEntry('ClusterBomb_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'ClusterBomb_USSR'))
        AddEntry('BridgeRepairer_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'BridgeRepairer_USSR'))
        AddEntry('Napalmstrike_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Napalmstrike_USSR'))
        AddEntry('Tankbuster_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'Tankbuster_USSR'))
        AddEntry('Child_FOAB_USSR_Phase2', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_FOAB_USSR_Phase2'))
        AddEntry('Child_FOAB_USSR_Phase3', Action(anhCheats.DropTeamTa, dropTaTeam, 'Child_FOAB_USSR_Phase3'))
        currentLevel -= 1
        theEntries.append(Entry('RUS Artillery support'))
        currentLevel += 1
        AddEntry('LightArtilleryBarrage_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'LightArtilleryBarrage_USSR'))
        AddEntry('TacticalNuke_USSR', Action(anhCheats.DropTeamTa, dropTaTeam, 'TacticalNuke_USSR'))
        AddEntry('TOR_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'TOR_RU'))
        AddEntry('MANPAD_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'MANPAD_RU'))
        AddEntry('OPFOR_MRBM_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'OPFOR_MRBM_RU'))
        AddEntry('Nuke_TBM_RU', Action(anhCheats.DropTeamTa, dropTaTeam, 'Nuke_TBM_RU'))
        AddEntry('DPRK_NUKE_MRBM', Action(anhCheats.DropTeamTa, dropTaTeam, 'DPRK_NUKE_MRBM'))
        currentLevel -= 1
        currentLevel -= 1
        currentLevel -= 1
        currentLevel -= 1
    currentLevel -= 1
    CalculateAllUniqueStrings()
    if currentEntry >= len(theEntries):
        currentEntry = len(theEntries) - 1
    counter = 0
    for entry in theEntries:
        if entry.myUniqueString == currentEntryStr:
            currentEntry = counter
        if entry.myUniqueString in theExpanded:
            entry.myIsExpanded = True
        counter += 1

    return


def AddEntry(aName, aClickOnAction=None, aInfo=-242):
    e = Entry(aName, aInfo)
    if aClickOnAction != None:
        e.myOnClickActions.append(aClickOnAction)
    theEntries.append(e)
    return


def PrintEntries():
    global currentPrintOffset
    allowedLevel = 0
    prevLevel = 0
    visibleEntryCounter = 0
    for idx in range(len(theEntries)):
        entry = theEntries[idx]
        if entry.myIsExpanded and entry.myLevel <= allowedLevel:
            allowedLevel += 1
        if entry.myLevel < prevLevel:
            allowedLevel -= prevLevel - entry.myLevel
        if entry.myLevel <= allowedLevel:
            if visibleEntryCounter >= currentPrintOffset:
                expanded = 0
                if idx + 1 < len(theEntries):
                    if entry.myLevel >= theEntries[idx + 1].myLevel:
                        expanded = 0
                    elif entry.myIsExpanded:
                        expanded = 2
                    else:
                        expanded = 1
                if idx == currentEntry:
                    Print(entry, True, expanded)
                else:
                    Print(entry, False, expanded)
            visibleEntryCounter += 1
            prevLevel = entry.myLevel
            continue
            continue


def Print(aEntry, aMarked, aExpandedMode=False):
    global currentPositionX
    global currentPositionY
    try:
        import wicp
    except Exception:
        return

    if not doRender:
        return
    color = DEFAULT_COLOR
    text = aEntry.GetText()
    if aMarked:
        color = MARKED_COLOR
    if aExpandedMode == 1:
        text = '+%s' % text
    elif aExpandedMode == 2:
        text = '-%s' % text
    try:
        ClientCommand('PrintText', text, currentPositionX + expansionWidth * aEntry.myLevel, currentPositionY, color)
    except Exception:
        return

    c = 0
    for a in aEntry.myScreenPositionList:
        if a == None:
            continue
        screenPos = wicp.World2Screen(a)
        if screenPos is not None:
            text = '<%s' % aEntry.myScreenNameList[c]
            try:
                ClientCommand('PrintText', text, screenPos[0], screenPos[1], SCREEN_MARKER_COLOR)
            except Exception:
                return

        if aEntry.myScreenRadiusList[c] > 0.0:
            import math
            nrOfMarkers = math.ceil(math.sqrt(aEntry.myScreenRadiusList[c]))
            nrOfMarkers += 1
            nrOfMarkers *= 2
            piSlice = 1.0 / nrOfMarkers
            pi2 = math.pi * 2
            for i in range(1, nrOfMarkers + 1):
                worldPos = Position()
                sliceSize = pi2 * i * piSlice
                worldPos.myX = a.myX + aEntry.myScreenRadiusList[c] * math.cos(sliceSize)
                worldPos.myY = a.myY
                worldPos.myZ = a.myZ + aEntry.myScreenRadiusList[c] * math.sin(sliceSize)
                screenPos = wicp.World2Screen(worldPos)
                if screenPos is not None:
                    try:
                        ClientCommand('PrintText', '*', screenPos[0], screenPos[1], SCREEN_MARKER_COLOR)
                    except Exception:
                        return

        c += 1

    if aMarked and aEntry.myScreenPosition:
        screenPos = wicp.World2Screen(aEntry.myScreenPosition)
        if screenPos is not None:
            text = '<%s' % aEntry.myValue
            try:
                ClientCommand('PrintText', text, screenPos[0], screenPos[1], SCREEN_MARKER_COLOR)
            except Exception:
                return

        if aEntry.myScreenRadius > 0.0:
            import math
            nrOfMarkers = math.ceil(math.sqrt(aEntry.myScreenRadius))
            nrOfMarkers += 1
            nrOfMarkers *= 2
            piSlice = 1.0 / nrOfMarkers
            pi2 = math.pi * 2
            for i in range(1, nrOfMarkers + 1):
                worldPos = Position()
                sliceSize = pi2 * i * piSlice
                worldPos.myX = aEntry.myScreenPosition.myX + aEntry.myScreenRadius * math.cos(sliceSize)
                worldPos.myY = aEntry.myScreenPosition.myY
                worldPos.myZ = aEntry.myScreenPosition.myZ + aEntry.myScreenRadius * math.sin(sliceSize)
                screenPos = wicp.World2Screen(worldPos)
                if screenPos is not None:
                    try:
                        ClientCommand('PrintText', '*', screenPos[0], screenPos[1], SCREEN_MARKER_COLOR)
                    except Exception:
                        return

    currentPositionY += TEXT_HEIGHT
    return


def Update():
    global currentPositionX
    global currentPositionY
    global currentPrintOffset
    global cursorPosLeft
    global cursorPosRight
    global firstStepDown
    global firstStepUp
    global leftMouseDown
    global nextStepDown
    global nextStepUp
    global rightMouseDown
    try:
        import wicp
    except Exception:
        return

    if not isActive:
        return
    if IsSinglePlayer() or not IsSinglePlayer():
        currentPositionX = startPosition.myX
        currentPositionY = startPosition.myY
        UpdateEntries()
        oldSelectedEntry = currentEntry
        cursorPosLeft = wicp.CheckMousePressed(MOUSE_LBUTTON)
        cursorPosRight = wicp.CheckMousePressed(MOUSE_RBUTTON)
        if cursorPosLeft and not leftMouseDown:
            HandleMousePressed(cursorPosLeft[0], cursorPosLeft[1], False)
            leftMouseDown = True
        if cursorPosLeft is None:
            leftMouseDown = False
        if cursorPosRight and not rightMouseDown:
            HandleMousePressed(cursorPosRight[0], cursorPosRight[1], True)
            rightMouseDown = True
        if cursorPosRight is None:
            rightMouseDown = False
        if wicp.CheckKeyDown(KEY_UP):
            if nextStepUp < GetCurrentTime():
                PrevEntry()
                if firstStepUp:
                    nextStepUp = GetCurrentTime() + 0.4
                    firstStepUp = False
                else:
                    nextStepUp = GetCurrentTime() + 0.03
        else:
            nextStepUp = GetCurrentTime()
            firstStepUp = True
        if wicp.CheckKeyDown(KEY_DOWN):
            if nextStepDown < GetCurrentTime():
                NextEntry()
                if firstStepDown:
                    nextStepDown = GetCurrentTime() + 0.4
                    firstStepDown = False
                else:
                    nextStepDown = GetCurrentTime() + 0.03
        else:
            nextStepDown = GetCurrentTime()
            firstStepDown = True
        if wicp.CheckKeyPressed(KEY_RIGHT):
            theEntries[currentEntry].OnKeyRight()
            Expand()
        if wicp.CheckKeyPressed(KEY_LEFT):
            theEntries[currentEntry].OnKeyLeft()
            Collapse()
        if wicp.CheckKeyPressed(KEY_ENTER):
            theEntries[currentEntry].OnRightClick()
        if wicp.CheckKeyPressed(KEY_PAGEUP):
            currentPrintOffset -= 4
            if currentPrintOffset < 0:
                currentPrintOffset = 0
        if wicp.CheckKeyPressed(KEY_PAGEDOWN):
            currentPrintOffset += 4
        if wicp.CheckKeyPressed(KEY_HOME):
            currentPrintOffset = 0
        SelectedUnit()
        PrintEntries()
        if theEntries[oldSelectedEntry].myUniqueString != theEntries[currentEntry].myUniqueString:
            theEntries[oldSelectedEntry].OnSelectionLost()
            theEntries[currentEntry].OnSelected()
    return


def NextEntry():
    global currentEntry
    entryCounter = currentEntry
    if currentEntry + 1 >= len(theEntries) or len(theEntries) < 2:
        return
    if IsExpanded(currentEntry):
        currentEntry += 1
    else:
        entryCounter += 1
        while theEntries[currentEntry].myLevel < theEntries[entryCounter].myLevel:
            entryCounter += 1
            if entryCounter >= len(theEntries):
                return
                continue
                continue

        currentEntry = entryCounter
    return


def PrevEntry():
    global currentEntry
    allowedLevel = 0
    prevLevel = 0
    lastEntryPrinted = 0
    for idx in range(len(theEntries)):
        entry = theEntries[idx]
        if entry.myIsExpanded and entry.myLevel <= allowedLevel:
            allowedLevel += 1
        if entry.myLevel < prevLevel:
            allowedLevel -= prevLevel - entry.myLevel
        if entry.myLevel <= allowedLevel:
            if idx == currentEntry:
                currentEntry = lastEntryPrinted
                return
            lastEntryPrinted = idx
            prevLevel = entry.myLevel
            continue
            continue

    return


def Expand():
    if currentEntry + 1 >= len(theEntries):
        return
    if theEntries[currentEntry + 1].myLevel > theEntries[currentEntry].myLevel:
        theEntries[currentEntry].myIsExpanded = True
        expStr = CalculateUniqueString(currentEntry)
        if expStr not in theExpanded:
            theExpanded.append(Expanded(expStr))
    return


def Collapse():
    theEntries[currentEntry].myIsExpanded = False
    expStr = CalculateUniqueString(currentEntry)
    if expStr in theExpanded:
        theExpanded.remove(expStr)


def CalculateAllUniqueStrings():
    parentStrings = []
    nextIndex = 0
    for entry in theEntries:
        entry.myUniqueString = entry.myValue
        for i in range(len(parentStrings) - 1, -1, -1):
            entry.myUniqueString += parentStrings[i]

        nextIndex += 1
        if nextIndex < len(theEntries):
            levelDiff = theEntries[nextIndex].myLevel - entry.myLevel
            if levelDiff > 0:
                parentStrings.append(entry.myValue)
            elif levelDiff < 0:
                for i in range(levelDiff, 0):
                    if len(parentStrings):
                        parentStrings.pop()
                        continue
                        continue

        levelDiff > 0


def CalculateUniqueString(aEntryIndex):
    expStr = '%s' % theEntries[aEntryIndex].myValue
    currentEntry = aEntryIndex
    for c in range(aEntryIndex, 0, -1):
        if theEntries[c].myLevel < theEntries[currentEntry].myLevel:
            expStr += '%s' % theEntries[c].myValue
            currentEntry = c
            continue
            continue

    return expStr


def HandleMousePressed(x, y, rightClick=False):
    global currentEntry
    allowedLevel = 0
    prevLevel = 0
    if x < mouseStartPosX or x > mouseStartPosX + mouseTextWidth or y < mouseStartPosY:
        return
    indx = int((y - mouseStartPosY) / mouseTextHeight)
    stepCounter = 0
    visibleEntryCounter = 0
    for idx in range(len(theEntries)):
        entry = theEntries[idx]
        if entry.myIsExpanded and entry.myLevel <= allowedLevel:
            allowedLevel += 1
        if entry.myLevel < prevLevel:
            allowedLevel -= prevLevel - entry.myLevel
        if entry.myLevel <= allowedLevel:
            if visibleEntryCounter >= currentPrintOffset:
                if indx == stepCounter:
                    currentEntry = idx
                    if rightClick:
                        theEntries[currentEntry].OnRightClick()
                    elif theEntries[currentEntry].myIsExpanded:
                        Collapse()
                    else:
                        Expand()
                    return
                stepCounter += 1
            visibleEntryCounter += 1
            prevLevel = entry.myLevel
            continue
            continue

    return


def SelectedUnit():
    global lastSelectedUnit
    try:
        import wicp
    except Exception:
        return

    unitId = wicp.GetSelectedUnit(1)
    if unitId == -1:
        lastSelectedUnit = None
        return
    if unitId == lastSelectedUnit:
        return
    import wic
    lastSelectedUnit = wic.game.Units[unitId]
    return


def IsLOSToggle():
    if anhCheats.anhLos == None:
        return ' False '
    else:
        return ' True '
    return


def IsInvulnerabilityToggle():
    if anhCheats.anhInvulnerability == False:
        return ' False '
    else:
        return ' True '


def IsTeam(aTeam):
    if createUnitsTeam == aTeam:
        return ' True '
    else:
        return ' False '


def SetCreateTeam(aTeam):
    global createUnitsTeam
    createUnitsTeam = aTeam


def IsInReinforcement(aType):
    if anhCheats.IsUnitTypeAdded(aType):
        return ' Added '
    else:
        return ' Remove '


def IsTaMarkerOn(aType):
    if anhCheats.taMarker == aType:
        return ' Active '
    else:
        return ''


def SetDropTaTeam(aTeam):
    global dropTaTeam
    dropTaTeam = aTeam


def IsDropTaTeam(aTeam):
    if dropTaTeam == aTeam:
        return ' Active '
    else:
        return ''


def Start():
    DebugMessage('anhViewer::Start')
    if wicg.IsSinglePlayer():
        Repeat(0.01, Action(CheckKey))
    else:
        import clientimports
        clientimports.Repeat(0.01, Action(CheckKey))


lastSelectedUnit = None

def CheckKey():
    import wicp
    if wicp.CheckKeyDown(29):
        if wicp.CheckKeyDown(56):
            if wicp.CheckKeyPressed(46):
                Toggle()


Start()