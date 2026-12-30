# Environment Library Index — Krushak Village

> **Status:** `DRAFT — AWAITING OWNER APPROVAL`  
> **Single Source of Truth:** All 12 core environment plates + Residential Area, mapped to their permanent repository folders, colors, materials, dimensions, fixed features, and current asset status.

---

## Master Location Registry (12 Core Locations + Residential Cluster)

| # | Location ID | Name | Folder | Dimensions / Scale | Core Colors & Materials | Primary Owner / Cast | Current Plate Status |
|---:|---|---|---|---|---|---|---|
| 1 | `LOC-AERIAL-OVERVIEW` | **Full Aerial Village View** | [AERIAL-OVERVIEW/](../ENVIRONMENT-LIBRARY/AERIAL-OVERVIEW/) | `600m × 500m` | Lush emerald/ochre patchwork, ivory-cream roofs + terracotta cluster, grand banyan center | Full village canon | **`master-aerial.jpg` SAVED (`READY FOR APPROVAL`)** |
| 2 | `LOC-VILLAGE-SQUARE` | **Village Square (`चौक`)** | [VILLAGE-SQUARE/](../ENVIRONMENT-LIBRARY/VILLAGE-SQUARE/) | `35m × 35m` | Banyan green, weathered sandstone *chabutra*, warm ochre earth, ivory lime-wash backdrop | Ensemble, Chacha Ji | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 3 | `LOC-TEA-STALL` | **Village Tea Stall (`चाय की टपरी`)** | [TEA-STALL/](../ENVIRONMENT-LIBRARY/TEA-STALL/) | `10m × 8m` | Weathered teak, oxidized tin awning, muted teal-blue counter (`#3F6E75`), brass kettle | Chacha Ji, Raju, Ganesh, Laxman | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 4 | `LOC-SARPANCH-OFFICE` | **Sarpanch Office (`पंचायत भवन`)** | [SARPANCH-OFFICE/](../ENVIRONMENT-LIBRARY/SARPANCH-OFFICE/) | `22m × 16m` | Cream lime-wash, terracotta tile roof, dark-teak flat-lintel pillars, blank green board | Sarpanch Ji | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 5 | `LOC-FARM-SCHOOL` | **Krushak Farm School + Tech Demo** | [FARM-SCHOOL/](../ENVIRONMENT-LIBRARY/FARM-SCHOOL/) | `38m × 28m` total | Red-brick low parapet, bamboo/teak pillars, terracotta roof, blank chalkboard, drip-demo beds | Dr. Sharma, Master Ji | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 6 | `LOC-MARKET` | **Village Market (`मंडी`)** | [MARKET/](../ENVIRONMENT-LIBRARY/MARKET/) | `48m × 34m` | Sun-faded saffron/indigo/maroon tarps, woven bamboo, burlap tan, vibrant produce | Laxman, Ganesh | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 7 | `LOC-VILLAGE-POND` | **Village Pond (`तालाब / घाट`)** | [VILLAGE-POND/](../ENVIRONMENT-LIBRARY/VILLAGE-POND/) | `55m × 40m` | Jade-blue reflective water, grey-tan sandstone steps, Pipal green, pink-white lotus | Chacha Ji, Ensemble | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 8 | `LOC-SAGAR-PADDY` | **Sagar's Paddy Farm (`धान का खेत`)** | [SAGAR-PADDY-FIELD/](../ENVIRONMENT-LIBRARY/CROP-FIELDS/SAGAR-PADDY-FIELD/) | `120m × 90m` | Emerald young rice, reflective shallow water, warm mud bunds, ivory pump shed | Sagar (`CHR-SAGAR`) | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 9 | `LOC-RAJU-MAIZE` | **Raju's Maize Farm (`मक्का का खेत`)** | [RAJU-MAIZE-FIELD/](../ENVIRONMENT-LIBRARY/CROP-FIELDS/RAJU-MAIZE-FIELD/) | `95m × 80m` | Bright maize green, ochre soil ridges, bamboo stakes & twine, lone neem tree | Raju (`CHR-RAJU`) | **`master-morning.jpg` SAVED *(neem fix queued)*** |
| 10 | `LOC-GANESH-VEG` | **Ganesh's Vegetable Farm (`सब्ज़ी की बारी`)** | [GANESH-VEGETABLE-FARM/](../ENVIRONMENT-LIBRARY/CROP-FIELDS/GANESH-VEGETABLE-FARM/) | `75m × 65m` | Mixed vegetable greens, damp dark loam, bamboo trellises, thatch corner, stone well | Ganesh (`CHR-GANESH`) | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 11 | `LOC-LAXMAN-WATERMELON` | **Laxman's Watermelon Farm (`तरबूज का खेत`)** | [LAXMAN-WATERMELON-FIELD/](../ENVIRONMENT-LIBRARY/CROP-FIELDS/LAXMAN-WATERMELON-FIELD/) | `105m × 80m` | Sandy-loam tan, dark-green striped melons, golden straw, beige sorting tarp | Laxman (`CHR-LAXMAN`) | **`master-evening.jpg` + `cam-c-reverse-nw-evening.jpg` SAVED** |
| 12 | `LOC-MAIN-ROAD` | **Main Village Road (`मुख्य मार्ग`)** | [MAIN-ROAD/](../ENVIRONMENT-LIBRARY/MAIN-ROAD/) | `5.5m` wide spine | Compacted warm ochre earth, sandstone curb edge, mango/bougainvillea shade canopy | All arriving/leaving cast | **`master-morning.jpg` SAVED (`READY FOR APPROVAL`)** |
| 13 | `LOC-RESIDENTIAL-AREA` | **Residential Houses (`आवासीय बस्ती`)** | [RESIDENTIAL-AREA/](../ENVIRONMENT-LIBRARY/RESIDENTIAL-AREA/) | `70m × 65m` | 12–14 lime-washed courtyard homes, terracotta roofs, carved teak doors, Tulsi planters | Chacha Ji + core farmers | `REFERENCE TEMPLATE READY` |

---

## Standard Image File Naming Inside Each Location Folder

Every folder uses consistent, predictable filenames so scripts and Flow/Veo pipelines never break:
- `master-aerial.jpg` *(Aerial overview only — `16:9` master map + optional `9:16` establishing crop)*
- `master-morning.jpg` *(Vertical `9:16` East sunrise key light)*
- `master-evening.jpg` *(Vertical `9:16` West golden-hour light)*
- `cam-b-medium.jpg`, `cam-c-closeup.jpg`, `cam-d-interaction.jpg`, `cam-e-path.jpg` *(Generated on demand per [camera-library.md](camera-library.md))*

## Character Home & Workplace Quick Reference

| Character | Approved Master Ref | Workplace Location | Home / Hangout |
|---|---|---|---|
| **Sagar** | [SAGAR/master-ref.jpg](../CHARACTER-LIBRARY/SAGAR/master-ref.jpg) | `LOC-SAGAR-PADDY` | `LOC-RESIDENTIAL-AREA` (NE edge) |
| **Raju** | [RAJU/master-ref.jpg](../CHARACTER-LIBRARY/RAJU/master-ref.jpg) | `LOC-RAJU-MAIZE` | `LOC-RESIDENTIAL-AREA` (East lane) |
| **Ganesh** | [GANESH/master-ref.jpg](../CHARACTER-LIBRARY/GANESH/master-ref.jpg) | `LOC-GANESH-VEG` | `LOC-RESIDENTIAL-AREA` (SW edge) |
| **Laxman** | [LAXMAN/master-ref.jpg](../CHARACTER-LIBRARY/LAXMAN/master-ref.jpg) | `LOC-LAXMAN-WATERMELON` | `LOC-RESIDENTIAL-AREA` (SE edge) |
| **Sarpanch Ji** | [sarpanch-ji-master-ref.jpg](../CHARACTER-LIBRARY/SUPPORTING-CAST/sarpanch-ji-master-ref.jpg) | `LOC-SARPANCH-OFFICE` | Cottage West of Panchayat |
| **Dr. Sharma** | [dr-sharma-master-ref.jpg](../CHARACTER-LIBRARY/SUPPORTING-CAST/dr-sharma-master-ref.jpg) | `LOC-FARM-SCHOOL` | Visiting via `LOC-MAIN-ROAD` |
| **Master Ji** | [master-ji-master-ref.jpg](../CHARACTER-LIBRARY/SUPPORTING-CAST/master-ji-master-ref.jpg) | `LOC-FARM-SCHOOL` + Tech Demo | East lane cottage near School |
| **Chacha Ji** | [chacha-ji-master-ref.jpg](../CHARACTER-LIBRARY/SUPPORTING-CAST/chacha-ji-master-ref.jpg) | `LOC-TEA-STALL` (hangout) | Courtyard house in `LOC-RESIDENTIAL-AREA` |
