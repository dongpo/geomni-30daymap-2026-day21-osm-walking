#!/bin/sh
set -eu
# 已保存 Geofabrik 2026-11-09 全臺快照，不以今日快照覆蓋。
osmium tags-filter outputs/day11-spatial-v4/source/taiwan-261109.osm.pbf w/highway=footway,pedestrian,steps,living_street,residential,tertiary,secondary,primary,unclassified n/highway=crossing -o outputs/day21-osm-walking-v1/source/walking.osm.pbf --overwrite
