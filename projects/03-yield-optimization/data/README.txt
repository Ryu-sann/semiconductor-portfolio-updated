Place secom.data and secom_labels.data here.
Source: https://archive.ics.uci.edu/dataset/179/secom

Expected checksums (verify with `md5sum secom.data`):
secom.data        MD5 e4716cda08f7e67afe99a199eec6a801  (1567 rows x 590 columns)
secom_labels.data MD5 ec589b71d8fd35adef98bca758bcc545  (1567 rows: label + timestamp)

Note: the label file quotes the timestamp, so pandas reads it as ONE field,
not a separate date and time column.
