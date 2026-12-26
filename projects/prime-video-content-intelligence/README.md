# Prime Video | Content Intelligence

An independent, AI-assisted business analytics portfolio case study for Mysha Fahmida Khan. The interactive dashboard prototype uses the historical Amazon Prime catalog listing, not live subscriptions or audience engagement.

[Open the published interactive Tableau dashboard](https://public.tableau.com/app/profile/mysha.fahmida.khan/viz/PrimeVideoContentIntelligence/PrimeVideoContentIntelligence) · [Download the dark-theme interactive prototype](Prime_Video_Content_Intelligence.html)

## Executive findings

- **9,668** unique title IDs: 7,814 movies (80.8%) and 1,854 TV shows (19.2%).
- **Drama** is the most common individual genre tag (3,687 titles); comedy (2,099) and action (1,657) follow. Genres are multi-label; counts overlap.
- **2021** is the most common release year (1,442 titles); release year is not the catalog addition date.
- **9,331 titles (96.5%)** have an age-rating value. This is not an IMDb/customer rating.
- Country is missing for 8,996 titles (93.0%) and actual date added is missing for 9,513 (98.4%). They are not fit for geographic or acquisition-trend KPIs.

## Reproduce and audit

1. Download the historical source [Amazon Prime Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/amazon-prime-movies-and-tv-shows) by Shivam Bansal (CSV used from [public data mirror](https://github.com/undiscovered-genius/Netflix-Prime-Hotstar-Dashboard-Power-BI/blob/main/dataset/amazon_prime_titles.csv)).
2. Run `python prepare.py amazon_prime_titles.csv output`. The script removes redundant IDs, trims metadata, separates movie minutes from series seasons, and preserves missing rating as Unspecified. All 9,668 input IDs are unique. It excludes plot descriptions, cast, and title names.
3. Open the standalone HTML dashboard in a browser (save locally if viewing on GitHub). Filter by type, decade, or age classification; all charts and metrics recalculate.
4. Follow the BI implementation guide for native Tableau / Power BI measures and the many-to-many genre bridge. A native Tableau Public edition is published (four views with content-type cross-filtering); the Power BI edition remains an implementation guide. Tableau uses the first-listed genre to keep title counts exclusive; the HTML prototype shows all genre tags.

## Design rationale and limitations

Dark navy with cyan and amber; clear comparison, count labels, and filters. Release-year profile separates pre-2000 releases from individual years. Genre shares are non-exclusive. Dataset is a historical listing spanning release years 1920–2021, not a live platform census. No evidence of subscribers, viewing hours, platform revenue, or current title availability; conclusions are about metadata in this dataset only. Not affiliated with Amazon. 
