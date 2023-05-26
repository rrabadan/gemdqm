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

server.workspace('DQMContent', 1, 'GEM', 'ME0', '^ME0/', '',
                 'ME0/Layouts/00 Occupancy GE0 Ch1',
                 'ME0/Layouts/01 Occupancy GE0 Ch2',
                 'ME0/Layouts/02 Occupancy GE0 Ch3',
                 'ME0/Layouts/03 Occupancy GE0 Ch4',
                )
