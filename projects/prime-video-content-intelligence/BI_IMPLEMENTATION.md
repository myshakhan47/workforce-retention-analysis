# Native BI implementation guide

## Power Query
Import the source CSV; promote headers; trim text; remove rows with blank show_id and remove duplicates by show_id. Keep title ID, type, release_year, rating, listed_in, duration, country and date_added. Convert year to integer and add decade = Number.RoundDown([release_year]/10)*10. Replace blank rating with Unspecified. Split duration at its first space; convert numeric portion to integer. Movie minutes and TV seasons must remain separate fields. Create a referenced query Genres: keep show_id and listed_in, split listed_in by comma **into rows**, trim and remove duplicates by (show_id, genre). Use a one-to-many relationship Titles[show_id] → Genres[show_id]. Do not sum per-genre counts into unique catalog titles.

## DAX measures (Power BI)
```DAX
Total Titles = DISTINCTCOUNT(Titles[show_id])
Movies = CALCULATE([Total Titles], KEEPFILTERS(Titles[type] = "Movie"))
TV Shows = CALCULATE([Total Titles], KEEPFILTERS(Titles[type] = "TV Show"))
Movie Share = DIVIDE([Movies], [Total Titles])
Rated Titles = CALCULATE([Total Titles], KEEPFILTERS(Titles[rating] <> "Unspecified"))
Rating Coverage = DIVIDE([Rated Titles], [Total Titles])
Genre Titles = DISTINCTCOUNT(Genres[show_id])
```

## Tableau
Connect to the prepared CSV, set Release Year numeric discrete or convert to integer dimension. The title-level data includes Genre Tags and First Listed Genre, where first is the source order and not a ranked primary genre. For all genre tags, create the bridge from the source by splitting Genre Tags into rows using Tableau Prep or Power Query. Relate on Title ID. Use these calculations:

- Title Count: `COUNTD([Title ID])`
- Movies: `COUNTD(IF [Content Type] = "Movie" THEN [Title ID] END)`
- TV Shows: `COUNTD(IF [Content Type] = "TV Show" THEN [Title ID] END)`
- Movie Share: `[Movies] / [Title Count]`
- Rating Coverage: `COUNTD(IF [Age Rating] <> "Unspecified" THEN [Title ID] END) / [Title Count]`
- Genre Count: `COUNTD([Title ID])` within each individual genre.
- Worksheets: KPI cards, stacked release-year bars, genre top-N bars, age-rating bars, content mix.
- Dashboard: tiled 1200×850; dark background, cyan/amber for Movie/TV Show; apply content type, decade and rating filters to all sheets using related data source. Use labels and tooltips with unique title counts.

## Demo outline (screen recording)
1. Introduce dashboard and historical data scope.
2. Explain title counts and movie dominance.
3. Filter to TV Shows; explain mix and genre changes.
4. Filter by 2020s release decade and clear filters.
5. Explain missing metadata and why views/revenue cannot be inferred.
