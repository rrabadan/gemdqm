# workspace method arguments:
#   type: Type of workspace. Use DQMContent for custom workspaces.
#   rank: Integer defining the order in which to show the workspaces
#   category: Column name of the column in which you want the workspace
#   name: Name of the workspace
#   match: Regular expression defining which elements to display (this acts as
#          filter on the complete tree)
#   layout: Folder to browse to when the layout button is clicked. If left
#           empty this is <name>/Layouts
#   *content: Layouts for the Quick Collection = what will be displayed when
#             the workspace is first opened

# This file can be edited by many people, please respect the formatting!
# (I.e.: Don't make a mess.)

# DQM workspaces:
server.workspace('DQMQuality', 0, 'Summaries', 'Summary')

server.workspace('DQMContent', 1, 'GEM', 'GE21QC8', '^GE21QC8/', '',
                 'GE21QC8/Layouts/00 AMC Status',
                 'GE21QC8/Layouts/01 OptoHybrid Status',
                 'GE21QC8/Layouts/02 Digi Occupancy 1',
                 'GE21QC8/Layouts/03 Digi Occupancy 2',
                 'GE21QC8/Layouts/04 RecHit Occupancy 1',
                 'GE21QC8/Layouts/05 RecHit Occupancy 2',
                 'GE21QC8/QC8Track/06 track chi2'
                )
