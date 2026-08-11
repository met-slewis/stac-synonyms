WITH RECURSIVE area_hierarchy AS (
    SELECT
        a.sqid,
        a.presentation_full_nm,
        a.feed_nm,
        at_.nm AS area_type,
        a.containing_area_sqid,
        a.sqid AS root_area_id,
        1 AS depth
    FROM "area" a
    JOIN area_type at_ ON a.area_type_sqid = at_.sqid
    UNION ALL
    SELECT
        parent.sqid,
        parent.presentation_full_nm,
        parent.feed_nm,
        at_.nm AS area_type,
        parent.containing_area_sqid,
        child.root_area_id,
        child.depth + 1
    FROM "area" parent
    JOIN area_type at_ ON parent.area_type_sqid = at_.sqid
    JOIN area_hierarchy child ON child.containing_area_sqid = parent.sqid
),
location_synonyms AS (
    SELECT
        ls.location_sqid,
        JSON_AGG(
            JSON_BUILD_OBJECT(
                'synonym_name', ls.nm,
                'synonym_type', lst.nm
            ) ORDER BY lst.nm
        ) AS synonyms
    FROM location_synonym ls
    JOIN location_synonym_type lst ON lst.sqid = ls.synonym_type_sqid
    GROUP BY ls.location_sqid
),
location_area_hierarchy AS (
    SELECT
        l.sqid AS location_id,
        JSON_AGG(
            JSON_BUILD_OBJECT(
                'area_name', ah.presentation_full_nm,
                'area_feed_name', ah.feed_nm,
                'area_feed_type', ah.area_type
            ) ORDER BY ah.depth DESC
        ) AS area_hierarchy
    FROM location l
    JOIN area_hierarchy ah ON l.area_sqid = ah.root_area_id
    GROUP BY l.sqid
)
select
    lah.area_hierarchy,
    l.feed_nm AS location_feed_nm,
    ls.synonyms,
    l.presentation_full_nm AS location_name,
    l.presentation_short_nm AS location_short_name,
    lt.nm AS location_type,
    l."zone" || '.' || l.local_time_ref AS tz,
    l.latitude,
    l.longitude,
    l.elevation
FROM location l
JOIN location_type lt ON lt.sqid = l.location_type_sqid
LEFT JOIN location_synonyms ls ON l.sqid = ls.location_sqid
LEFT JOIN location_area_hierarchy lah ON l.sqid = lah.location_id;