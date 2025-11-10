import streamlit as st

def generate_workout_plan(age, health_issues, time_available, goal):
    """Generuoja mankštos planą pagal vartotojo duomenis"""
    
    # Nustatyti intensyvumą pagal amžių
    if age < 30:
        intensity = "vidutinio-aukšto"
        rest_days = 1
    elif age < 50:
        intensity = "vidutinio"
        rest_days = 2
    else:
        intensity = "žemo-vidutinio"
        rest_days = 2
    
    # Pritaikyti pagal sveikatos problemas
    has_issues = health_issues.lower() not in ["nėra", "neturiu", ""]
    if has_issues:
        intensity = "žemo"
        rest_days = 3
    
    # Pasirinkti pratimus pagal tikslą
    if "numesti svorio" in goal.lower():
        focus = "kardio"
        exercises = {
            "šilimas": "5-10 min lengvas bėgimas ar ėjimas",
            "pagrindiniai": ["Bėgimas/greitasis ėjimas (20-30 min)", "Šokdynės (3x20 kartų)", 
                           "Kalabrėk (3x15 kartų)", "Lipimas laiptais (15 min)"],
            "atsipalaidavimas": "Tempimas (5 min)"
        }
    elif "raumenų" in goal.lower():
        focus = "jėgos"
        exercises = {
            "šilimas": "5 min lengvi pratimai",
            "pagrindiniai": ["Atsisėdimai (3x15 kartų)", "Atsistupimai (3x12 kartų)", 
                           "Plankė (3x30 sek)", "Prisitraukimai (3x10 kartų)", 
                           "Dubens kėlimas (3x15 kartų)"],
            "atsipalaidavimas": "Tempimas (5 min)"
        }
    else:
        focus = "bendras"
        exercises = {
            "šilimas": "5 min lengvi pratimai",
            "pagrindiniai": ["Bėgimas (15 min)", "Atsisėdimai (2x15 kartų)", 
                           "Atsistupimai (2x12 kartų)", "Plankė (2x20 sek)", 
                           "Tempimas (10 min)"],
            "atsipalaidavimas": "Gilūs kvėpavimai (3 min)"
        }
    
    # Generuoti savaitės planą
    plan = f"""
## 📅 SAVAITĖS MANKŠTOS PLANAS

**Jūsų profilis:**
- Amžius: {age} metai
- Intensyvumas: {intensity}
- Laikas per dieną: {time_available} min
- Tikslas: {goal}
- Poilsio dienų: {rest_days} per savaitę

---

"""
    
    workout_days = 7 - rest_days
    day_names = ["Pirmadienis", "Antradienis", "Trečiadienis", "Ketvirtadienis", 
                 "Penktadienis", "Šeštadienis", "Sekmadienis"]
    
    for i, day in enumerate(day_names):
        plan += f"### {day}\n\n"
        
        # Poilsio dienos
        if i == 2 and rest_days >= 1:  # Trečiadienis
            plan += "🛌 **POILSIO DIENA**\n"
            plan += "- Lengvas pasivaikščiojimas (15-20 min)\n"
            plan += "- Tempimas\n\n"
        elif i == 6 and rest_days >= 2:  # Sekmadienis
            plan += "🛌 **POILSIO DIENA**\n"
            plan += "- Poilsis arba lengva joga\n\n"
        elif i == 4 and rest_days >= 3:  # Penktadienis
            plan += "🛌 **POILSIO DIENA**\n"
            plan += "- Aktyvus poilsis\n\n"
        else:
            plan += f"💪 **Aktyvios Mankštos Diena** ({focus} fokusas)\n\n"
            plan += f"**Šilimas ({exercises['šilimas']})**\n\n"
            plan += "**Pagrindiniai pratimai:**\n"
            for exercise in exercises['pagrindiniai']:
                plan += f"- {exercise}\n"
            plan += f"\n**Atsipalaidavimas ({exercises['atsipalaidavimas']})**\n\n"
    
    # Papildomi patarimai
    plan += """
---

## 💡 SVARBŪS PATARIMAI

1. **Pradėkite lėtai** - pirmą savaitę atlikite 70% rekomenduojamų pratimų
2. **Klausykitės kūno** - jei jaučiate skausmą, sustokite
3. **Gerkite vandenį** - bent 2L per dieną
4. **Miegokite pakankamai** - 7-8 valandas per naktį
5. **Maitinkitės sveikai** - daug baltymų ir daržovių

"""
    
    if has_issues:
        plan += "\n⚠️ **SVARBU:** Turite sveikatos problemų - PRIEŠ PRADEDANT pasikonsultuokite su gydytoju!\n"
    
    return plan

# Streamlit UI
st.set_page_config(page_title="Mankštos Planuotojas", page_icon="💪", layout="wide")

st.title("💪 Personalizuotas Mankštos Planuotojas")
st.write("Gaukite pritaikytą mankštos režimą vienai savaitei!")

# Forma duomenų surinkimui
with st.form("workout_form"):
    st.subheader("Įveskite savo duomenis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input(
            "Jūsų amžius (metais)",
            min_value=10,
            max_value=100,
            value=30,
            step=1
        )
        
        health_issues = st.text_area(
            "Žinomos sveikatos problemos",
            placeholder="Pvz.: nugaros skausmai, astma, širdies problemos, arba 'Nėra'",
            height=100
        )
    
    with col2:
        time_available = st.slider(
            "Kiek laiko galite skirti mankštai per dieną? (minutės)",
            min_value=10,
            max_value=180,
            value=30,
            step=5
        )
        
        goal = st.selectbox(
            "Ko siekiate?",
            options=[
                "Numesti svorio",
                "Priaugti raumenų",
                "Numesti svorio ir priaugti raumenų",
                "Pagerinti ištvermę",
                "Išlaikyti formą"
            ]
        )
    
    submitted = st.form_submit_button("🏋️ Generuoti Mankštos Planą", use_container_width=True)

# Generuoti planą kai forma pateikta
if submitted:
    with st.spinner("Kuriamas jūsų personalizuotas mankštos planas... ⏳"):
        workout_plan = generate_workout_plan(age, health_issues, time_available, goal)
        
        st.success("✅ Jūsų mankštos planas paruoštas!")
        
        # Rodyti planą
        st.subheader("📋 Jūsų Savaitės Mankštos Režimas")
        st.markdown(workout_plan)
        
        # Papildoma informacija
        st.divider()
        st.info("""
        **💡 Patarimai:**
        - Prieš pradedant naują mankštos programą, pasikonsultuokite su gydytoju
        - Klausykite savo kūno ir nepersistenkite
        - Išlikite nuoseklūs - rezultatai ateina su laiku
        - Nepamirškite tinkamai maitintis ir gerti pakankamai vandens
        """)

# Šoninė juosta su informacija
with st.sidebar:
    st.header("ℹ️ Apie programą")
    st.write("""
    Ši programa sukuria personalizuotą mankštos planą pagal jūsų:
    
    - 🎂 Amžių
    - 🏥 Sveikatos būklę
    - ⏰ Turimą laiką
    - 🎯 Tikslus
    
    Planas yra pritaikytas pagal jūsų poreikius ir saugus jūsų sveikatos būklei.
    """)
    
    st.divider()
    
    st.subheader("🔒 Privatumas")
    st.write("Jūsų duomenys naudojami tik mankštos plano generavimui ir nėra saugomi.")
