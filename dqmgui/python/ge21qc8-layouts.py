def GE21QC8Layout(i, p, *rows): i["GE21QC8/Layouts/" + p] = DQMItem(layout=rows)

###############################################################################
# Digi Occupancy
###############################################################################
GE21QC8Layout(dqmitems, '00 AMC Status',
    [{'path': 'GE21QC8/DAQStatus/AMCStatus/fedId10',
      'description': 'AMC Status FED 10'}],
    [{'path': 'GE21QC8/DAQStatus/AMCStatus/fedId11',
      'description': 'AMC Status FED 11'}]
)

GE21QC8Layout(dqmitems, '01 OptoHybrid Status',
    [{'path': 'GE21QC8/DAQStatus/OHStatus/fedId10_amc0',
      'description': 'OH Status FED 10'}],
    [{'path': 'GE21QC8/DAQStatus/OHStatus/fedId11_amc0',
      'description': 'OH Status FED 11'}]
)

GE21QC8Layout(dqmitems, '02 Digi Occupancy 1',
    [
      {'path': 'GE21QC8/Digi/digi_occ_ch1', 'description': 'Digi Occupancy Chamber 1'},
      {'path': 'GE21QC8/Digi/digi_occ_ch3', 'description': 'Digi Occupancy Chamber 3'},
      {'path': 'GE21QC8/Digi/digi_occ_ch5', 'description': 'Digi Occupancy Chamber 5'},
    ]
)

GE21QC8Layout(dqmitems, '03 Digi Occupancy 2',
    [
      {'path': 'GE21QC8/Digi/digi_occ_ch7', 'description': 'Digi Occupancy Chamber 7'},
      {'path': 'GE21QC8/Digi/digi_occ_ch9', 'description': 'Digi Occupancy Chamber 9'},
      {'path': 'GE21QC8/Digi/digi_occ_ch11', 'description': 'Digi Occupancy Chamber 11'},
    ]
)

GE21QC8Layout(dqmitems, '04 RecHit Occupancy 1',
    [
      {'path': 'GE21QC8/RecHit/rechit_occ_ch1', 'description': 'RecHit Occupancy Chamber 1'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch3', 'description': 'RecHit Occupancy Chamber 3'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch5', 'description': 'RecHit Occupancy Chamber 5'},
    ]
)

GE21QC8Layout(dqmitems, '05 RecHit Occupancy 2',
    [
      {'path': 'GE21QC8/RecHit/rechit_occ_ch7', 'description': 'RecHit Occupancy Chamber 7'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch9', 'description': 'RecHit Occupancy Chamber 9'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch11', 'description': 'RecHit Occupancy Chamber 11'},
    ]
)


GE21QC8Layout(dqmitems, '06 track_chi2',
    [{'path': 'GE21QC8/QC8Track/track_chi2', 'description': 'Normalized Track Chi2'}]
)
