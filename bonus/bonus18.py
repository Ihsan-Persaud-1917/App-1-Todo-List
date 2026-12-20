import PySimpleGUI as sg
import zip_extractor

theme = sg.theme("Black")

label1 = sg.Text("Select Archive:")
input1 = sg.Input(key="Source")
choose_button1 = sg.FileBrowse("Choose", key='file')


label2 = sg.Text("Select destination folder:", )
input2 = sg.Input(key="Dest")
choose_button2 = sg.FolderBrowse("Choose", key='folder')

extraction_button = sg.Button("Extraction")
output_label = sg.Text(key='output', text_color='white')

window = sg.Window("File Extractor", 
                   layout=[[label1, input1, choose_button1], 
                           [label2, input2, choose_button2],
                           [extraction_button, output_label]])

while True:
        event, values = window.read()
        print(f"1. {event}\n2. {values}")
        filepath = values['file']
        folder = values['folder']
        match event:
            case 'Extraction':
                zip_extractor.extract_archive(filepath, folder)
                window['output'].update(value='Extraction completed')
        
            case sg.WIN_CLOSED:
                break

window.close()