def ME0Layout(i, p, *rows): i["ME0/Layouts/" + p] = DQMItem(layout=rows)

###############################################################################
# Digi Occupancy
###############################################################################
ME0Layout(dqmitems, '00 Occupancy GE0 Ch1',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch1',
            'description': 'Digi Occupancy'}])

ME0Layout(dqmitems, '01 Occupancy GE0 Ch2',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch2',
            'description': 'Digi Occupancy'}])

ME0Layout(dqmitems, '02 Occupancy GE0 Ch3',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch3',
            'description': 'Digi Occupancy'}])

ME0Layout(dqmitems, '03 Occupancy GE0 Ch4',
          [{'path': 'ME0/Digis/digi_occ_GE0_ch4',
            'description': 'Digi Occupancy'}])
