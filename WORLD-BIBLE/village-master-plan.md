# Village Master Plan — Krushak Village (कृषक विलेज)

> **Status:** `DRAFT — AWAITING OWNER APPROVAL` (Pre-Aerial Lock)  
> **Scope:** Permanent 3D animated world blueprint — **Pan-India** rural aesthetic, **Realistic Cinematic 3D** style (`APPROVED` in [visual-style.md](visual-style.md)).  
> **Total World Footprint:** `~600 m (East–West) × ~500 m (North–South)` (`~30 hectares / ~74 acres` core set, ringed by distant gentle green ridge & treeline).  
> **Coordinate Origin (`0, 0`):** Center trunk of the great Banyan Tree in `LOC-VILLAGE-SQUARE`.

---

## 1. Master Spatial Concept

Krushak Village is designed like a real, living Indian farming settlement—never a random collage of isolated AI backdrops. Every road, canal, boundary wall, rooftop, well, and shade tree belongs to **one permanent geographical world** reusable across hundreds of episodes.

```mermaid
flowchart TB
    CANAL["NORTH: Distant Low Ridge & Lined Irrigation Canal (West→East)"]
    SAGAR["LOC-SAGAR-PADDY<br/>Sagar's Paddy Farm<br/>(-110m, +135m · NW Lowland)"]
    RAJU["LOC-RAJU-MAIZE<br/>Raju's Maize Farm<br/>(+115m, +125m · NE Ridge)"]
    RES["LOC-RESIDENTIAL-AREA<br/>12–14 Courtyard Homes<br/>incl. Chacha Ji's House (-55m, +15m)"]
    SARPANCH["LOC-SARPANCH-OFFICE<br/>Sarpanch Office / Panchayat<br/>(0m, +32m · Faces South)"]
    SQUARE["LOC-VILLAGE-SQUARE<br/>Banyan Tree & Chabutra<br/>(0m, 0m · World Origin)"]
    TEA["LOC-TEA-STALL<br/>Chai Tapri<br/>(+26m, -14m · SE Corner)"]
    SCHOOL["LOC-FARM-SCHOOL<br/>Krushak Farm School + Tech Demo<br/>(+85m, +10m · East Hub)"]
    GANESH["LOC-GANESH-VEG<br/>Ganesh's Vegetable Farm<br/>(-175m, -10m · West Well Belt)"]
    POND["LOC-VILLAGE-POND<br/>Village Pond / Talab + Ghat<br/>(-75m, -85m · SW-Mid)"]
    LAXMAN["LOC-LAXMAN-WATERMELON<br/>Laxman's Watermelon Farm<br/>(+95m, -135m · S-SE Sandy Loam)"]
    MARKET["LOC-MARKET<br/>Village Market / Mandi<br/>(-85m, -160m · SW Highway Edge)"]
    ROAD["LOC-MAIN-ROAD<br/>Main Village Road<br/>(South Entry → Square → East/North Lanes)"]

    CANAL --> SAGAR
    CANAL --> RAJU
    SAGAR --- RES
    SAGAR --- SARPANCH
    RES --- SQUARE
    RES --- GANESH
    RES --- POND
    SARPANCH --- SQUARE
    SQUARE --- TEA
    TEA --- SCHOOL
    SCHOOL --- RAJU
    GANESH --- POND
    POND --- MARKET
    SQUARE --- ROAD
    ROAD --- MARKET
    ROAD --- LAXMAN
    LAXMAN --- MARKET
    LAXMAN --- SCHOOL
```

---

## 2. Master Zone Grid (Approximate Footprint & Coordinates)

| Zone / Location | ID | Center `(X, Y)` | Footprint | Key Neighbor Connection |
|---|---|---:|---:|---|
| **Full Aerial Village** | `LOC-AERIAL-OVERVIEW` | `(0, 0)` | `600m × 500m` | Captures all 12 zones inside one unified bowl |
| **Village Square** | `LOC-VILLAGE-SQUARE` | `(0, 0)` | `35m × 35m` | Hub for Main Road, West lane, East lane, Sarpanch steps |
| **Sarpanch Office** | `LOC-SARPANCH-OFFICE` | `(0, +32m)` | `22m × 16m` | North edge of Square; rear low wall faces Paddy canal lane |
| **Village Tea Stall** | `LOC-TEA-STALL` | `(+26m, -14m)` | `10m × 8m` | SE corner of Square; directly faces Banyan *chabutra* |
| **Krushak Farm School + Tech Demo** | `LOC-FARM-SCHOOL` | `(+85m, +10m)` | `38m × 28m` | East road between Tea Stall and Raju's Maize southern path |
| **Residential Area** | `LOC-RESIDENTIAL-AREA` | `(-55m, +15m)` | `70m × 65m` | Quiet cluster of 12–14 homes West/NW of Square (incl. Chacha Ji) |
| **Village Pond (`Talab`)** | `LOC-VILLAGE-POND` | `(-75m, -85m)` | `55m × 40m` | South of houses, East of Ganesh's well, North of Market |
| **Village Market (`Mandi`)** | `LOC-MARKET` | `(-85m, -160m)` | `48m × 34m` | Main highway entry (keeps delivery tempos out of homes) |
| **Main Village Road** | `LOC-MAIN-ROAD` | South→Center→East | `5.5m` wide main, `3m` lanes | Links Highway → Market → Square → School → Farm tracks |
| **Sagar's Paddy Farm** | `LOC-SAGAR-PADDY` | `(-110m, +135m)` | `120m × 90m` | NW lowland fed by North irrigation canal |
| **Raju's Maize Farm** | `LOC-RAJU-MAIZE` | `(+115m, +125m)` | `95m × 80m` | NE slightly elevated plot bordering Farm School lane |
| **Ganesh's Vegetable Farm** | `LOC-GANESH-VEG` | `(-175m, -10m)` | `75m × 65m` | West side beside stone pulley well & marigold hedge |
| **Laxman's Watermelon Farm** | `LOC-LAXMAN-WATERMELON` | `(+95m, -135m)` | `105m × 80m` | S-SE sandy-loam field linked directly West to Market by cart track |

---

## 3. Road Network & Circulation Hierarchy

1. **Primary Main Village Road (`5.5 m` wide — compacted ochre earth with weathered stone curb edges & drainage swale):**  
   Enters from the **South rural highway** → passes **Market (`W`)** & **Laxman's cart spur (`E`)** → glides North past a mango-tree curve → opens straight into **`LOC-VILLAGE-SQUARE`**.
2. **East–West Village Spine (`3.5 m` wide — packed earth & partial brick paving inside village core):**  
   **Ganesh's Veg Farm (`W`)** → curves past **Residential lanes** → crosses **Village Square** → passes **Tea Stall (`SE`)** → reaches **Krushak Farm School (`E`)** → forks NE to **Raju's Maize** and SE to **Laxman's Watermelon**.
3. **North Farm Lane / Bund Path (`2.5–3.0 m` wide):**  
   Runs behind **Sarpanch Office** & **Residential cluster** connecting **Sagar's Paddy bunds (`NW`)** directly across to **Raju's Maize (`NE`)** — the path Sagar and Raju walk in Week 1–2!
4. **Pond Footpath (`2.0 m` wide — sandstone stepping borders):**  
   Connects **Residential Area (`S`)** down to **Village Pond North Ghat** and wraps West toward **Ganesh's Farm Well** and South to **Market rear gate**.
5. **Residential Alleyways (`1.8–2.2 m` wide):**  
   Intimate lime-washed courtyard lanes with terracotta awnings, clay planters, bicycles, and stone threshold stoops.

---

## 4. Signature Rural Elements (Fixed Landmarks)

- **Trees:**
  - **Grand Banyan Tree** at `(0, 0)` — absolute visual anchor visible from almost every village center shot.
  - **Old Pipal Tree** beside the **North Ghat of Village Pond** (iconic reflection + evening bench).
  - **Neem Trees** marking residential courtyards and the lone corner shade tree inside **Raju's Maize Farm**.
  - **Mango & Tamarind Windbreak** along the North canal bank and southern highway curve.
- **Water Infrastructure:**
  - **Lined Irrigation Canal** along the far North edge flowing West → East.
  - **Village Pond (`Talab`)** with sandstone stepped *ghat* on North edge and lotus/reeds on South bank.
  - **Stone Pulley Farm Well** at the NE edge of Ganesh's Vegetable Farm + community clay *matka* water stand at Village Square.
  - **Brick Pump Shed** at the corner of Sagar's Paddy Field.
- **Boundary Walls & Fencing:**
  - Low lime-washed stone/mud-plaster walls (`0.9–1.2 m`) around Sarpanch Office, Farm School, and Residential courtyards.
  - Natural green hedges, bamboo stakes, and marigold borders around crop farms (no urban concrete walls or barbed-wire industrial fencing!).
- **Overhead Utility Restraint:** Keep electrical lines minimal/clean on rustic wooden/concrete poles only along the Main Road entrance so skies remain clean and painterly for vertical `9:16` framing.

---

## 5. Character Home & Workplace Mapping (Fixed Canon)

> **Rule:** Never redesign approved characters. Always pair with their approved `R3D` master portraits in [CHARACTER-LIBRARY/](../CHARACTER-LIBRARY/).

| Character | Approved ID | Fixed Workplace Location | Fixed Home / Hangout | Primary Story Sightline |
|---|---|---|---|---|
| **Sagar** (Paddy) | `CHR-SAGAR` | `LOC-SAGAR-PADDY` (NW lowland) | `LOC-RESIDENTIAL-AREA` (NE cluster edge, short walk to paddy) | Bunds looking toward canal & Panchayat roof |
| **Raju** (Maize) | `CHR-RAJU` | `LOC-RAJU-MAIZE` (NE ridge + staked patch) | `LOC-RESIDENTIAL-AREA` (East lane facing Square) | Maize aisle toward Farm School & neem tree |
| **Ganesh** (Vegetables) | `CHR-GANESH` | `LOC-GANESH-VEG` (W well belt) | `LOC-RESIDENTIAL-AREA` (SW edge near pond footpath) | Raised beds & pulley well toward village roofs |
| **Laxman** (Watermelon) | `CHR-LAXMAN` | `LOC-LAXMAN-WATERMELON` (S-SE sandy loam) | `LOC-RESIDENTIAL-AREA` (SE near Main Road) | Sorting canopy toward cart road & Market |
| **Sarpanch Ji** | `CHR-SARPANCH` | `LOC-SARPANCH-OFFICE` (North edge of Square) | Adjacent tidy courtyard cottage West of Panchayat | Veranda looking South over Banyan Square |
| **Dr. Sharma** | `CHR-DR-SHARMA` | `LOC-FARM-SCHOOL` (Main pavilion) | Visiting scientist (scooter/satchel arrives via Main Road) | Pavilion chalkboard facing lush NE fields |
| **Master Ji** | `CHR-MASTER-JI` | `LOC-FARM-SCHOOL` + **Tech Demo Area** | East lane cottage near School | Drip-demo beds, plain weather station & tablet table |
| **Chacha Ji** | `CHR-CHACHA-JI` | `LOC-TEA-STALL` (SE Square daily hangout) | `LOC-RESIDENTIAL-AREA` (Traditional carved-door courtyard home near Square) | Banyan *chabutra* & Tea Stall morning bench |

*(Future-episode core farmers—**Mohan** Soybean, **Harpal** Wheat, **Balwant** Cotton, **Shankar** Sugarcane—live in reserved outer plots documented in [village-geography.md](village-geography.md) so the core village stays uncluttered until their Season 1 arcs expand!)*

---

## 6. Build Order (Strict Approval Gate)

1. **Step 1 (Current):** Review & approve this Master Plan, World Bible docs, and the 12 Nano Banana prompts in [krushak-village-master-prompts.md](../PROMPTS/IMAGE/krushak-village-master-prompts.md).
2. **Step 2:** Generate **`LOC-AERIAL-OVERVIEW` (Full Aerial Village View)** first — lock the real master layout!
3. **Step 3:** Generate the **11 individual location reference plates** anchored visually to the approved architecture, lighting, and color contract.
4. **Step 4:** Generate secondary camera angles (`Cam B–E` from [camera-library.md](camera-library.md)) only as upcoming episodes need them.
