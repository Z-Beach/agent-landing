# T-ENVIRONMENTAL-OBSERVATION — Public environmental sensing and cross-modal inference

**Status:** Research concept and source directory. No integrated observatory has been implemented or validated.  
**Date added:** 2027-01-01  
**Provenance:** User-led concept development; assistant-added architecture and source research.  
**Related topics:** T-SCIENCE, T-ENVIRONMENT, T-SOCIETY, T-INFRA, T-CONTINUITY.

## Core concept

Build a distributed environmental-observation network from lawful public data sources. Small specialist processes or micro-agents filter routine data and identify candidate events. More capable specialist agents interpret selected observations. A coordinating research agent compares evidence across locations and modalities.

The system should not require every agent to watch every live feed. Most streams are quiet or repetitive. Use lightweight sampling, background modelling, motion/scene-change detection, and small computer-vision models first; forward event clips, keyframes, metadata, and uncertainty to specialist agents only when useful.

## Observation layers

1. **Street and transport cameras:** visible traffic, road conditions, public-space wildlife sightings where visible, closures, and broad traffic patterns.
2. **Forest, park, and wildlife cameras:** habitat activity, species observations, seasonal behavior, nesting/watering activity. Avoid publishing precise sensitive nest/den locations.
3. **Radio transmitter/tower registries:** geographic context for known registered antenna structures and licensed stations. These are infrastructure-location records, not live radio measurements.
4. **Radio propagation / receiver networks:** geolocated reports such as WSPRNet, PSKReporter, and Reverse Beacon Network. These describe radio reception/propagation reports, not a universal map of all broadcast signals or a direct wildlife detector.
5. **Weather and hydrology:** station observations, rainfall, temperature, wind, humidity, river/stream and soil-moisture measurements where available.
6. **Satellite and land observations:** vegetation indices, surface temperature, land cover, water, burn scars, and changes in agricultural/forest landscapes.
7. **Other public environmental sensors:** air quality, visibility/haze, tide, ocean buoy, wildfire and snow observations.

## Public source directory

The links below are starting points discovered during the 2027-01-01 research pass. Access conditions vary. "Publicly viewable" does not automatically mean unrestricted bulk downloading, continuous polling, model training, redistribution, or republication. Re-check each source's current terms, rate limits, attribution requirements, and technical availability before building an automated collector.

### Street / road / transport cameras

- **Caltrans QuickMap** — https://quickmap.dot.ca.gov/  
  California traffic map with camera snapshots, traffic speeds, closures, incidents, and message signs. Caltrans explains that its camera layer generally uses still snapshots rather than full-motion video, and that refresh rates vary. Useful as a first local pilot; not a general unrestricted video API. FAQ: https://quickmap.dot.ca.gov/trafficMapFaq.html
- **Caltrans Live Traffic Cameras / CWWP map** — http://cwwp2.dot.ca.gov/vm/iframemap.htm  
  Caltrans public camera map referenced in its public resources. Verify feed availability and use conditions at the source.
- **511 SF Bay Open Data** — https://511.org/open-data  
  Regional traffic, transit, toll and work-zone feeds. Requires an API key; not all endpoints are camera imagery. FAQ: https://511.org/about/faq
- **State DOT and regional 511 portals** — use each state's official Department of Transportation / 511 portal as the primary source. Coverage, still-image cadence, stream availability, API terms, and attribution differ by jurisdiction.
- **LiveTrafficCam source registry (third-party index)** — https://bzsasson.github.io/traffic-camera-sources/  
  A directory of official US DOT/511 camera sources, camera locations, and measured availability. Treat it as a discovery/index layer; follow through to the operating agency and honor its terms.

### Forest / park / wildlife / nature cameras

- **US National Park Service webcams** — https://www.nps.gov/subjects/watchingwildlife/webcams.htm  
  Official index of park webcams, including wildlife and landscape cameras.
- **Explore.org livecams** — https://explore.org/livecams  
  Large public-facing collection of wildlife and nature cameras. Individual camera owners may impose reuse, recording, attribution, or redistribution conditions. Viewing access is not blanket permission to re-stream or archive.
- **Parks Canada wildlife webcams and remote cameras** — https://parks.canada.ca/nature/science/controle-monitoring/cameras  
  Official park webcam and camera-monitoring information, including live wildlife cameras.
- **CIRA Federal Lands Webcam list** — https://views.cira.colostate.edu/fed/Pub/Webcams.aspx  
  Directory of webcams around federally protected lands and ecosystems, including national parks and forests. Feed owners and refresh rates vary.
- **H.J. Andrews Experimental Forest webcams** — https://webcam.oregonstate.edu/andrews  
  Research-forest webcam and time-lapse resource; check current stream status.
- **AirNow webcam directory** — https://www.airnow.gov/resources/web-cams/  
  Links to webcams in multiple US regions, often useful for landscape visibility and haze context; some links are operated by third parties.

### Radio towers, transmitter sites, and propagation observations

- **FCC Antenna Structure Registration (ASR)** — https://wireless2.fcc.gov/UlsApp/AsrSearch/asrRegistrationSearch.jsp  
  US registry/search for antenna structures that meet FCC registration criteria. It is not a complete inventory of every antenna, nor a live signal-strength feed.
- **REC Networks FMmap** — https://new.recnet.com/FMmap  
  Map of US AM/FM broadcast transmitter facility locations, based on REC Networks' station database. Check update date and station status; this is a location map, not a live propagation monitor.
- **HamSCI data portal** — https://www.hamsci.org/data  
  Research access to aggregated, geolocated PSKReporter, WSPRNet, and Reverse Beacon Network (RBN) data, plus personal space-weather-station data.
- **WSPRNet** — https://www.wsprnet.org/  
  Volunteer weak-signal amateur-radio reception reports useful for studying HF propagation. Respect service policies and data-use requirements.
- **PSKReporter** — https://pskreporter.info/  
  Volunteer amateur-radio reception reporting and mapping; represents participating stations and reports, not all radio traffic.
- **Reverse Beacon Network** — https://reversebeacon.net/  
  Automated amateur-radio reception reports. Coverage depends on participating receivers and operating conditions.
- **HamSCI Amateur Radio Communications Database / HARC PLOT** — access path and documentation linked from HamSCI's data page. Useful for scientific analysis of radio propagation and space-weather effects.

### Weather / atmosphere / hydrology

- **NOAA MADIS** — https://madis.ncep.noaa.gov/  
  Integrates observations from NOAA and partner networks, with historical data and quality-control flags. Access method and dataset restrictions vary; public datasets are available, some mesonets require additional access.
- **NOAA MADIS data portal** — https://madis-data.ncep.noaa.gov/  
  On-demand access and API documentation; accounts/distribution categories may apply to some datasets.
- **AirNow** — https://www.airnow.gov/  
  Public US air-quality information and related webcam directory.
- **USGS Water Data** — https://waterdata.usgs.gov/  
  Streamflow, groundwater, and water-quality observations for hydrological context.
- **Synoptic Data Viewer** — https://viewer.synopticdata.com/  
  Map and discovery interface for weather-station observations; access to APIs and data products may depend on provider and terms.

### Satellite / land cover / agriculture

- **NASA HLS vegetation indices** — https://data.nasa.gov/dataset/hls-sentinel-2-multi-spectral-instrument-vegetation-indices-daily-global-30-m-v2-0-90ed0  
  Harmonized Landsat/Sentinel-2 vegetation indices; useful for monitoring vegetation condition and change. Product resolution/revisit/cloud cover mean it is not continuous ground truth.
- **NASA Landsat data overview** — https://science.nasa.gov/mission/landsat/data-overview/  
  Long-running Earth-observation archive for land-surface change.
- **USGS Landsat Data Access / EarthExplorer** — https://www.usgs.gov/landsat-missions/landsat-data-access  
  Public access to Landsat products and tools, including vegetation and surface-condition products.
- **NASA Acres farmer resources** — https://www.nasaacres.org/farmers  
  Curated links to public agricultural observation tools, including USDA Rangeland Analysis Platform, USGS EarthExplorer, Copernicus Sentinel, and Fields of the World.
- **Copernicus Data Space Ecosystem** — https://dataspace.copernicus.eu/  
  Access to Copernicus satellite data, including Sentinel imagery; registration and service terms may apply.

## Cross-modal inference examples

An agricultural region cannot be directly observed by a particular agent, but that agent may receive:
- weather observations showing low rainfall and high temperatures;
- wildlife agents reporting changed bird, insect, or mammal activity;
- public traffic data showing altered freight or machinery patterns;
- satellite products showing vegetation-index decline;
- water gauges showing reduced streamflow.

A research agent could propose that the evidence is **consistent with** water stress or a seasonal agricultural transition. It must not claim the farm is failing or identify a cause from correlation alone. It should list alternative explanations (harvest timing, roadworks, migration, camera downtime, changes in receiver participation, cloud cover, etc.), source timestamps, quality flags, spatial uncertainty, and confidence.

## Animal movement between cameras

Camera observations can be mapped as sightings and possible corridors. Distinguish:
- a confirmed observation at one camera;
- a probable match between sightings;
- a hypothesized route between observation points;
- a confirmed individual identity (which requires strong evidence and may be inappropriate).

Similar-looking animals at different cameras must not automatically be treated as the same individual. Prefer population-level movement and habitat connectivity. Do not infer a precise animal route from sparse observations.

## Suggested micro-agent architecture

- **Feed registry agent:** records source owner, location, camera/sensor type, public URL, access method, refresh interval, license/terms, attribution, and last verified status.
- **Sampler:** polls only at permitted cadence; uses ETags/cache where possible; handles still-image snapshots as snapshots rather than pretending they are video.
- **Low-cost vision/signal filters:** detect changes and nominate candidate events.
- **Domain specialists:** wildlife, traffic, weather, radio propagation, vegetation, hydrology, air quality.
- **Correlation researcher:** joins observations by time and spatial uncertainty; checks alternative explanations and confounders.
- **Verifier:** checks provenance, timestamps, data quality, and whether evidence actually supports the proposed claim.
- **Archive agent:** preserves source metadata, keyframes/event clips only where permitted, summaries, confidence, and corrections.

## Privacy, safety, and research integrity

- Use official/public sources and documented APIs where possible. A page being publicly viewable does not grant permission to scrape, record, redistribute, or train on it.
- Respect terms, rate limits, robots/technical restrictions, attribution, copyright, and source-owner requests. Prefer APIs and downloadable datasets over repeated page scraping.
- Do not identify or track people, vehicles by registration, private homes, or private activity. Avoid face recognition and person re-identification. Minimize retention of incidental human imagery; blur or discard it where feasible.
- Do not publish precise locations of sensitive nests, dens, rare species, or vulnerable wildlife.
- Do not transmit radio, interfere with services, decode private communications, or attempt to geolocate non-consenting private transmitters. Use public registry metadata and explicitly public volunteer/research propagation datasets.
- Treat camera gaps, changed angles, stale images, receiver outages, and sampling differences as missing data, not as evidence that an animal or signal disappeared.
- Separate raw observation, machine interpretation, and human/agent hypothesis. Keep confidence and competing explanations visible.

## Open questions / next steps

1. Pick a small pilot region and a few sources with explicit terms and stable access.
2. Build a source registry before building collectors.
3. Test still-image sampling and change detection on a small number of cameras.
4. Compare false positives from leaves, shadows, rain, headlights, compression artifacts, and day/night transitions.
5. Add weather and satellite layers for context.
6. Only then test cross-camera animal corridor hypotheses and regional agricultural inference.
7. Measure cost per camera-hour, event recall, false-alarm rate, and source reliability before scaling.

## Source research notes

Initial public-source research conducted 2027-01-01. Some links are directories or public viewers, not guaranteed APIs. Source-specific technical availability and reuse permissions remain to be verified before automated ingestion.
