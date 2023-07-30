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
      {'path': 'GE21QC8/Digi/digi_occ_ch2', 'description': 'Digi Occupancy Chamber 2'},
      {'path': 'GE21QC8/Digi/digi_occ_ch3', 'description': 'Digi Occupancy Chamber 3'},
      {'path': 'GE21QC8/Digi/digi_occ_ch4', 'description': 'Digi Occupancy Chamber 4'},
    ]
)

GE21QC8Layout(dqmitems, '03 Digi Occupancy 2',
    [
      {'path': 'GE21QC8/Digi/digi_occ_ch5', 'description': 'Digi Occupancy Chamber 5'},
      {'path': 'GE21QC8/Digi/digi_occ_ch6', 'description': 'Digi Occupancy Chamber 6'},
      {'path': 'GE21QC8/Digi/digi_occ_ch7', 'description': 'Digi Occupancy Chamber 7'},
    ]
)

GE21QC8Layout(dqmitems, '04 RecHit Occupancy 1',
    [
      {'path': 'GE21QC8/RecHit/rechit_occ_ch2', 'description': 'RecHit Occupancy Chamber 2'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch3', 'description': 'RecHit Occupancy Chamber 3'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch4', 'description': 'RecHit Occupancy Chamber 4'},
    ]
)

GE21QC8Layout(dqmitems, '05 RecHit Occupancy 2',
    [
      {'path': 'GE21QC8/RecHit/rechit_occ_ch5', 'description': 'RecHit Occupancy Chamber 5'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch6', 'description': 'RecHit Occupancy Chamber 6'},
      {'path': 'GE21QC8/RecHit/rechit_occ_ch7', 'description': 'RecHit Occupancy Chamber 7'},
    ]
)
