# Dynamic RLS design (Power BI)
Create a Region dimension with one row per region, related 1:* to Sales. Add Entitlements with unique viewer-region pairs. Apply this expression to the Region role:
```dax
VAR Viewer = USERPRINCIPALNAME()
VAR RegionName = Region[region]
RETURN COUNTROWS(FILTER(Entitlements, Entitlements[viewer] = Viewer && Entitlements[region] = RegionName)) > 0
```
Ensure entitlement identifiers match authenticated users. Test as each role; confirm unmatched users see no rows. Restrict workspace edit permissions because privileged workspace roles can bypass RLS. The SQL demo simulates expected aggregates only.
