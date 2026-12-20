import PySimpleGUI as sg
import zip_creator

theme = sg.theme("Black")

label1 = sg.Text("Select files to compress:")
input1 = sg.Input(key="Source")
choose_button1 = sg.FileBrowse("Choose", key='file')


label2 = sg.Text("Select destination folder:", )
input2 = sg.Input(key="Dest")
choose_button2 = sg.FolderBrowse("Choose", key='folder')

compress_button = sg.Button("Compress")
output_label = sg.Text(key='output', text_color='white')

window = sg.Window("Archive Extractor", 
                   layout=[[label1, input1, choose_button1], 
                           [label2, input2, choose_button2],
                           [compress_button, output_label]])

while True:
        event, values = window.read()
        print(f"1. {event}\n2. {values}")
        filepath = values['file']
        folder = values['folder']
        match event:
            case 'Compress':
                zip_creator.make_archive(filepath, folder)
                window['output'].update(value='Compression completed')
        
            case sg.WIN_CLOSED:
                break

window.close()