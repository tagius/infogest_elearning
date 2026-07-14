import streamlit as st
import pandas as pd

st.set_page_config(layout="centered")

# ── Title & intro ────────────────────────────────────────────────────────────
st.title(":material/rocket_launch: Quick Start Protocol")

st.markdown("""
This is a condensed bench-side reference for running the full INFOGEST 2.0
*in vitro* digestion protocol.

↳ **Follow these steps sequentially during your experiment day.
All volumes and enzyme amounts must be confirmed in the INFOGEST 2.0 Calculator.**
""")

st.page_link(
    "pages/dashboard.py",
    label=":red-background[**Open the INFOGEST 2.0 Calculator → Dashboard**]",
    icon=":material/dashboard:",
)

st.write("---")

# ── Section 1: Preparations ──────────────────────────────────────────────────
st.header("1. :material/checklist: Preparations")

with st.container(border=True):
    st.markdown("##### 🧊 Equipment & Environment")
    st.markdown("""
1. Fill a Styrofoam box with crushed ice for enzyme and sample preservation.
2. Turn on the water bath, set the temperature to **37 °C**, and press **Start**.
3. Connect the magnetic stirrer and insert a stir bar into each sample tube.
   > During pH measurements and adjustments, position the stirrer directly beneath
   > the tube being titrated to maintain consistent mixing.
""")

with st.container(border=True):
    st.markdown("##### 🧪 Solutions & Reagents")
    st.markdown("""
4. Retrieve all simulated digestive solutions (**SSF, SGF, SIF**) and **CaCl₂**
   from the refrigerator in the algae corner.
5. Refill the MilliQ water supply from the Chem lab.
6. Warm up the **pH buffers** and the **simulated digestive fluids** in the water bath.
7. Insert the temperature sensor of the pH meter into a water-filled tube and seal
   the opening with Parafilm.
""")

with st.container(border=True):
    st.markdown("##### ⚙️ Calibration & Titrator Setup")
    st.markdown("""
8. To perform automatic titration with the **Ti-Touch Automatic Titrator**, follow
   the printed instructions in the plastic lab. Use **1 M HCl** and **1 M NaOH**
   and complete the initialization procedure as described.
9. Calibrate the pH meter using calibration solutions from the Chem lab.
   Check the brand (**Hamilton** or **Metrohm**) and select the corresponding
   profile on the device before calibrating.
10. Create a new titration method or load an existing one, following the
    instrument's printed instructions.
""")

with st.container(border=True):
    st.markdown("##### 🔬 Calculator & Enzyme Preparation")
    st.markdown("""
11. In the **INFOGEST 2.0 Calculator**, specify the number of samples to process.
    Verify that the enzyme lot number, activity, and purity match those in the
    calculator.
12. Weigh **RGE** or **Pepsin** and extra lipase according to the calculator
13. Dissolve the pre-weighed **RGE** and **Lipase** separately in the volume of
    MilliQ water specified in the enzyme preparation section of the calculator and place them on
    ice immediately.
""")
    st.info(
        "If the weighed amounts differ from target, enter the actual weight in the "
        "INFOGEST 2.0 Calculator to obtain the corrected MilliQ dissolution volume."
    )

st.write("---")

# ── Section 2: Oral Digestion ────────────────────────────────────────────────
st.header("2. :material/water_drop: Oral Digestion")
st.caption("⏱ Duration: 2 minutes")

st.markdown("""
1. Dispense to each sample the volumes of **SSF**, **CaCl₂**, and **MilliQ water**
   as indicated by the INFOGEST 2.0 Calculator.
2. Weigh the required amount of porcine **Amylase** and dissolve it in the volume
   of MilliQ water indicated in the enzyme preparation section of the calculator.
3. Dispense to each sample the volume of porcine **Amylase** as indicated by the
   calculator.
4. Mix thoroughly by vortexing to obtain a homogeneous mass. Turn the tube upside
   down to avoid bolus formation. Keep tubes closed to prevent evaporation.
5. Incubate the samples for **2 minutes**.
""")

st.warning(
    "**Microalgae samples:** Skip step 3 — do not add Amylase.",
    icon=":material/eco:"
)

st.write("---")

# ── Section 3: Gastric Digestion ─────────────────────────────────────────────
st.header("3. :material/science: Gastric Digestion")
st.caption("⏱ Duration: 2 hours")

st.markdown("""
1. Dispense to each sample the volumes of **SGF**, **CaCl₂**, and **MilliQ water**
   as indicated by the INFOGEST 2.0 Calculator.
2. Measure the initial pH of the samples. Adjust to **pH 3.0 ± 0.2** with the
   automatic titrator. Record the initial pH, volume of titrant added, and final
   pH reached.
3. Dispense to each sample the volumes of prepared **RGE** or **Pepsin** and ** extra Lipase** solution as
   indicated by the calculator.
4. **Start the timer for a 2-hour gastric incubation.**
""")

st.warning(
    "**Microalgae samples:** Do not add Lipase. Select **\"RGE only\"** in the "
    "enzyme preparation section of the calculator.",
    icon=":material/eco:"
)

with st.container(border=True):
    st.markdown("##### ⏰ Timed Tasks During Gastric Incubation")
    st.markdown("""
**At 25-30 minutes:**
- Re-adjust the pH to **3.0 ± 0.2**. Record the initial pH, volume of titrant
  added, and final pH reached.
- Accounting for the titrant volume added during *both* pH adjustments to pH 3,
  add MilliQ water according to the INFOGEST 2.0 Calculator.

**At 90 minutes:**
- Pre-weigh **Pancreatin** and **Bile** according to the enzyme preparation
  section of the calculator.
- Dissolve the Bile in the volume of **SIF** specified in the calculator,
  homogenise well, and pre-warm in the water bath.
- Keep Pancreatin on ice until the intestinal phase.
""")

st.success(
    "**After 2 hours of gastric incubation** → proceed immediately to "
    "Intestinal Digestion below.",
    icon=":material/check_circle:"
)

st.write("---")

# ── Section 4: Intestinal Digestion ──────────────────────────────────────────
st.header("4. :material/biotech: Intestinal Digestion")
st.caption("⏱ Duration: 2 hours")

st.markdown("""
1. Dispense to each sample the volumes of **SIF**, **CaCl₂**, and **MilliQ water**
   as indicated by the INFOGEST 2.0 Calculator.
2. Measure the initial pH of the samples. Adjust to **pH 7.0 ± 0.2** with the
   automatic titrator. Record the initial pH, volume of titrant added, and final
   pH reached.
3. Dissolve the pre-weighed **Pancreatin** in the volume of **SIF** specified in
   the enzyme preparation section of the calculator.
""")

with st.container(border=True):
    st.markdown("##### 🧂 Pancreatin Processing (Chem Lab)")
    st.warning(
    "**Use cold SIF** solution (4°C) to dissolve pancreatin powder. Do not use room temperature SIF, as this will cause clumping.",
    icon=":material/warning:"
   )
    st.markdown("""
1. Weigh pancreatin powder in a round-bottom 15 mL Falcon tube, add the required SIF volume to dissolve. Vortex well to break up clumps, then place in an ice beaker immediately.
2. Add a small magnet and stir for 10 min on a magnetic stirrer. 
   *Tape the Falcon tube down if the magnet spins it.*
3. Vortex again at 5 min, then mix again at 10 min.
4. With a P1000, do a few up-and-downs to check for remaining clumps and break them up.
5. Pipette the needed volume from the homogeneous suspension into the reaction tube - not all pancreatin will fully dissolve, so a homogeneous suspension is what matters. 
   *Keep the tube on ice until ready to add to the samples.*
""")
    st.info("""
Old pancreatin stock solution preparation:
- **Sonicate** for 5 minutes: frequency = **80**, power = **100**, temperature = **20 °C**
- **Centrifuge** at **2,000 × g** for **5 minutes**
- Use the **supernatant** in the next step.
        """)

st.markdown("""
4. Dispense to each sample the volumes of pre-warmed **Bile solution** and
   **Pancreatin supernatant** as indicated by the INFOGEST 2.0 Calculator.
5. **Start the timer for a 2-hour intestinal incubation.**
""")

with st.container(border=True):
    st.markdown("##### ⏰ Timed Tasks During Intestinal Incubation")
    st.markdown("""
**At 25 minutes:**
- Re-adjust the pH to **7.0 ± 0.2**. Record the initial pH, volume of titrant
  added, and final pH reached.
- Accounting for the titrant volume added during *both* pH adjustments to pH 7,
  add MilliQ water according to the INFOGEST 2.0 Calculator.

**During incubation:**
- Pre-label containers for full digest, supernatant, and pellet fractions.
- Follow the **Shutdown Procedure** of the Metrohm 916 Ti-Touch Automatic Titrator.
""")

st.write("---")

# ── Section 5: Methanol Precipitation ────────────────────────────────────────
st.header("5. :material/ac_unit: Methanol Precipitation")
st.caption("Stops digestion, precipitates proteins & prepares pellets — replaces heat inactivation")

st.markdown("""
Methanol precipitation is now used **instead of heat inactivation**. It stops the
digestion, precipitates the proteins, and yields freeze-dried pellets for
downstream analysis.
""")

st.warning(
    "**Microalgae samples:** Validate the inactivation method with your supervisor "
    "(**heat**, **methanol precipitation**, or **none**) before proceeding.",
    icon=":material/eco:"
)

with st.container(border=True):
    st.markdown("##### 🧪 Fractioning")
    st.markdown("""
1. Prepare labelled containers in advance.
2. After intestinal incubation, stop shaking and aliquot approximately **3/8**
   of each sample into labelled **full-digest tubes**. Freeze immediately.
3. Carry the remaining fraction through the methanol precipitation below.
""")

with st.container(border=True):
    st.markdown("##### ❄️ Protocol after INFOGEST")
    st.markdown("""
1. Add **ice-cold methanol** (**4× the volume** of the digested sample).
2. Incubate the samples at **−20 °C for 1 hour**.
3. Centrifuge at **4,000 × g for 15 minutes** in a pre-cooled centrifuge (**4 °C**).
4. Remove the supernatant (store for further analysis at **−20 °C**), leaving
   **1/6** of the supernatant volume in the tube.
   > *Example:* if you added 30 mL of methanol, leave 5 mL of supernatant behind
   > (there may be an interphase).
5. Resuspend the pellet in additional **methanol** (same volume as the one left
   behind in step 4).
   > *Example:* if you initially added 30 mL of methanol, now add 5 mL of methanol.
6. Centrifuge for **10 minutes at 4,000 × g and 4 °C**.
7. Remove **all** of the supernatant with a pipette.
8. **Repeat steps 5–7.**
9. Freeze the pellets in a **−80 °C** freezer.
10. **Freeze-dry** the pellets.
""")

st.info(
    "The volume of methanol is not given as a fixed number — the digested sample "
    "volume depends on the downstream experiment. Always add **4× the digested "
    "sample volume** of ice-cold methanol.",
    icon=":material/science:"
)

st.write("")

fraction_df = pd.DataFrame({
    "Fraction": ["Full digest", "Supernatant (methanol)", "Pellet"],
    "Approx. volume": ["≈ 3/8 of total", "≈ 5/8 of total", "Remainder"],
    "Processing": ["Frozen as-is", "Stored for analysis", "Methanol-washed ×2, freeze-dried"],
    "Short-term storage": ["−20 °C", "−20 °C", "−80 °C"],
    "Long-term storage": ["−80 °C", "−20 °C", "−80 °C"],
})
st.table(fraction_df)

st.write("")

# ── Alternative: Heat Inactivation (collapsed) ───────────────────────────────
with st.expander(":material/whatshot: Alternative method for enzyme inactivation (heat)", expanded=False):
    st.markdown("""
Heat inactivation is the **previous method**, kept here as an alternative. Discuss
with your supervisor before using it instead of methanol precipitation.

1. Set the water bath in Room **D11.1-3** (Patrick's lab) to **85 °C**.
   Allow approximately 30 minutes to stabilise.
2. Verify the temperature using the pH meter probe from the Chem lab.
3. Place food samples in the water bath for **15 minutes**, then transfer
   immediately onto ice.
""")
    st.info(
        "**Unsure about your sample type?** Discuss heating conditions with "
        "Fengzheng or Thomas before proceeding.",
        icon=":material/help:"
    )

st.write("---")

# ── Footer ────────────────────────────────────────────────────────────────────
st.page_link(
    "pages/dashboard.py",
    label=":red-background[**Open the INFOGEST 2.0 Calculator → Dashboard**]",
    icon=":material/dashboard:",
)

st.write("")

if st.button(":material/quiz: Continue here → Take the Quiz", type="primary"):
    st.switch_page("pages/quiz.py")
