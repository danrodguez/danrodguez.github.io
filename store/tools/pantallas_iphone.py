"""Añade a una COPIA de ScreensTest de cada app las pantallas como se ven en iPhone e iPad (i_* y p_*), para capturas.py iphone.
Uso: desde la carpeta que tiene las copias de los repos, una sola vez: python3 pantallas_iphone.py
"""
import glob,re
P='@Config(qualifiers = "w1024dp-h1366dp-xhdpi")'
H=lambda h:f'@Config(qualifiers = "w393dp-h{h}dp-xxhdpi")'
def pads(c): return f'''
    @Test {P}
    fun iPadLight() = shot("p_1", content = {c})

    @Test {P}
    fun iPadDark() = shot("p_2", theme = Theme.DARK, content = {c})
'''
T={
'Caduca':f'''
    @Test {H(1300)}
    fun iDinners() = shot("i_cenas", content = dinnersScreen(storeEn))
'''+pads('home()'),
'Cumple':pads('home'),
'Desaparecidos':'''
    private fun iHome(): @Composable () -> Unit = {
        HomeScreen(
            DesaparecidosData(area = malaga, km = 50, following = listOf("2")), HomeFilter.ALL, Remote.Ready(list()), Remote.Ready(list().take(1)),
            photos, today, LatLng(36.72, -4.42), false, {}, {}, {}, {}, {}, {}, {}, {}, {}, {},
        )
    }
'''+pads('iHome()'),
'Inventario':f'''
    @Test {H(900)}
    fun iRoom() = shot("i_habitacion") {{ val d = data(); RoomScreen(d.room("storage")!!, d, {{}}, {{}}, {{}}, {{}}, null) }}

    @Test {H(1000)}
    fun iSheet() = shot("i_ficha") {{ val d = drawn().let {{ x -> x.copy(things = x.things.map {{ it.copy(photo = "", receipt = "") }}) }}; ThingSheet(d.things[0], d, today, {{}}, {{}}) }}
'''+pads('home()'),
'Mascotas':f'''
    private fun iPet(name: String, tab: String?) {{
        val pet = data.pets[0].copy(bag = com.danielrp.mascotas.domain.FoodBag("2026-11-01", 12_000, 330))
        val all = data.copy(pets = listOf(pet) + data.pets.drop(1))
        shot(name) {{ PetScreen(pet, all, today, true, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}) }}
        if (tab != null) {{
            rule.onNodeWithText(tab).performClick()
            rule.mainClock.advanceTimeBy(1000)
            rule.onRoot().captureRoboImage("build/screenshots/store/${{if (storeEn) "en" else "es"}}/$name.png")
        }}
    }}

    private fun iHome(): @Composable () -> Unit = {{ HomeScreen(data, today, true, true, false, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, null) }}

    @Test {H(1100)}
    fun iHomeScreen() = shot("i_inicio", content = iHome())

    @Test {H(1700)}
    fun iCare() = iPet("i_ficha", null)

    @Test {H(1700)}
    fun iWeight() = iPet("i_peso", t("Peso", "Weight"))
'''+pads('iHome()'),
'Turnos':f'''
    private fun iHome(): @Composable () -> Unit = {{
        val d = data()
        TabShell(Tab.CALENDAR, {{}}) {{ HomeScreen(d, d.calendars[0], today, true, true, false, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, null, nowMinutes = 22 * 60, onPunch = {{}}) }}
    }}

    @Test fun iToday() = shot("i_hoy") {{
        val d = data()
        TabShell(Tab.TODAY, {{}}) {{ TodayScreen(d, d.calendars[0], today, true, true, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, {{}}, onExample = {{}}, nowMinutes = 22 * 60, onPunch = {{}}) }}
    }}

    @Test fun iFeed() = shot("i_calendario") {{
        FeedScreen(
            url = "https://cuentas.danielrp.workers.dev/v1/cal/9f2c4b7e1a8d3f6c0b5e2a7d9c4f1e8b.ics",
            calendars = listOf(ShiftCalendar("me", ""), ShiftCalendar("p", "Ana")), source = "me",
            signedIn = true, ios = true, working = false, message = null,
            onBack = {{}}, onSignIn = {{}}, onSource = {{}}, onCreate = {{}}, onRemove = {{}}, onShare = {{}}, onOpen = {{}},
        )
    }}
'''+pads('iHome()'),
'TemporizadorWifi':f'''
    private fun iData() = data().let {{ d -> d.copy(measurements = d.measurements.map {{ it.copy(rssi = null, linkMbps = null, freqMhz = null) }}) }}
    private fun iHome(): @Composable () -> Unit = {{ HomeScreen(iData(), {{}}, {{}}, {{}}, {{}}, {{}}) }}

    @Test {H(1300)}
    fun iHomeScreen() = shot("i_inicio", content = iHome())

    @Test fun iMeasuring() = shot("i_midiendo") {{
        MeasureScreen(iData(), "k", TestState(TestState.Step.Download, 14, 4, 151.3), null, true, {{}}, {{}}, {{}}, {{}})
    }}

    @Test {H(1200)}
    fun iResult() = shot("i_resultado", theme = Theme.DARK) {{
        val d = iData(); val m = d.measurements[3]
        MeasureScreen(d, "d", TestState(TestState.Step.Done, m.pingMs, m.jitterMs, m.downMbps, m.upMbps, saved = m), null, true, {{}}, {{}}, {{}}, {{}})
    }}

    @Test {H(1100)}
    fun iRoom() = shot("i_habitacion") {{ val d = iData(); RoomScreen(d, d.rooms[2], {{}}, {{}}, {{}}, {{}}, {{}}, {{}}) }}

    @Test {H(1100)}
    fun iPlan() = shot("i_plano") {{
        PlanScreen(iData().withRoomAt("r", 0.25f, 0.75f).withRoomAt("k", 0.75f, 0.78f).withRoomAt("d", 0.22f, 0.2f), {{}}, {{}}, {{ _, _, _ -> }})
    }}
'''+pads('iHome()'),
}
for r,c in T.items():
    f=glob.glob(f'{r}/app/src/test/java/com/danielrp/*/screens/ScreensTest.kt')[0]
    s=open(f).read().rstrip(); assert s.endswith('}')
    open(f,'w').write(s[:-1]+c+'}\n')
