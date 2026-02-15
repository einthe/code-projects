import os


def input_to_tuple():
    tuple_dictionary = {'B' : ('Beatport', 2), 'Q' : ('Qobuz', 3)}
    print('Choose format: Beatport(B) or Qobuz(Q)')
    input_string = input().upper()
    if input_string not in tuple_dictionary.keys():
        raise Exception('Invalid input! Valid: (B/Q)')
    else:
        return tuple_dictionary[input_string]


def rename(tuple, commit_rename=False):
    origin_string = tuple[0]
    split_number = tuple[1]
    filenames = os.listdir()
    for filename in filenames:
        if '.wav' in filename:
            old_filename = filename
            filename = filename.replace('.wav', '')
            if len(filename_split := filename.split(' - ')) == split_number:
                song_name = filename_split[-1].strip()
                artists = filename_split[-2].strip()
                artists = ', '.join([artist.strip() for artist in artists.split(',')])
                new_filename = f'{song_name} - {artists} ({origin_string}).wav'
                if commit_rename == True:
                    os.rename(old_filename, new_filename)
                else:
                    print(old_filename, '----->', new_filename)
    if commit_rename == True:
        print('Rename complete!')


def main():
    origin_tuple = input_to_tuple()
    
    rename(origin_tuple)
    
    print('Confirm rename: (Y/N)')
    confirmation = input().upper()
    
    if confirmation == 'Y':
        rename(origin_tuple, True)
    else:
        print('Rename canceled!')


main()