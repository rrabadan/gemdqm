def ME0Layout(i, p, *rows): i["ME0/Layouts/" + p] = DQMItem(layout=rows)

_ME0_OFF_TWIKI = '<a href="https://twiki.cern.ch/twiki/bin/view/CMS/GEMPPDOfflineDQM">Link to TWiki</a>'

###############################################################################
# Digi Occupancy
###############################################################################
ME0Layout(dqmitems, 'Occupancy GE0 Ch1',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch1',
            'description': _ME0_OFF_TWIKI}])

ME0Layout(dqmitems, 'Occupancy GE0 Ch2',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch2',
            'description': _ME0_OFF_TWIKI}])

ME0Layout(dqmitems, 'Occupancy GE0 Ch3',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch3',
            'description': _ME0_OFF_TWIKI}])

ME0Layout(dqmitems, 'Occupancy GE0 Ch4',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch4',
            'description': _ME0_OFF_TWIKI}])
