# InSight entry data

The [NASA Planetary Data System InSight entry archive](https://pds-atmospheres.nmsu.edu/data_and_services/atmospheres_data/INSIGHT/insight_edl.html) describes the reconstruction by the Royal Observatory of Belgium.

Open the [archive directory](https://atmos.nmsu.edu/PDS/data/PDS4/insight_edl_bundle/data/) and save these files beside this README. If the browser displays the XML in a tab, use **Download Linked File** or **Save Link As** from the directory listing.

- [edl_complete.tab](https://atmos.nmsu.edu/PDS/data/PDS4/insight_edl_bundle/data/edl_complete.tab) contains the data table.
- [edl_complete.xml](https://atmos.nmsu.edu/PDS/data/PDS4/insight_edl_bundle/data/edl_complete.xml) describes the fields and units.

Keep the original names and extensions. The repository's .gitignore keeps both downloads local when you use Git. Run the check from the parent folder.

```sh
python3 src/check_data.py
```

Read the [reconstruction notes](https://atmos.nmsu.edu/PDS/data/PDS4/insight_edl_bundle/document/reconstruction.txt) before plotting. The atmospheric reconstruction uses -999 for missing data at high altitude. Treat missing values according to each field's definition.
