import os
import subprocess
import re


params = {
    'color' : 'green',
    'extension' : 'mkv',
    'url' : '',
    'filenames' : {
        'input' : '',
        'video' : '',
        'audio' : '',
        'audio_pcm' : '',
        'output' : ''
    },
    'file_numbers' : False,
    'audio_encode_bit_depth' : '16',
    'chrome_cookie_profiles' : {
        '3' : 'Profile 3',
        '4' : 'Profile 4'
    },
    'audio_bit_depth_dict' : {
        '16' : ('pcm_s16le', 'LPCM16'),
        '24' : ('pcm_s24le', 'LPCM24'),
        '32' : ('pcm_s32le', 'LPCM32')
    }
}


def create_filenames(params):
    input_name = input(print_color('Filename:\n', params['color']))
    params['filenames']['input'] = input_name
    params['filenames']['video'] = input_name + '_video'
    params['filenames']['audio'] = input_name + '_audio'
    params['filenames']['audio_pcm'] = input_name + '_audio_pcm'
    params['filenames']['output'] = input_name


def find_file(filename):
    extensions = ['webm', 'mkv', 'mp4', 'wav', 'mp3']
    
    for extension in extensions:
        file = filename + '.' + extension
        if os.path.exists(file):
            return file
        
    return False


def print_color(string, color='not_specified', style='not_specified', background_color='not_specified'):
    colors = {
        'black': '\033[30m',
        'red': '\033[31m',
        'green': '\033[32m',
        'yellow': '\033[33m',
        'blue': '\033[34m',
        'magenta': '\033[35m',
        'cyan': '\033[36m',
        'white': '\033[37m',
        'bright_black': '\033[90m',
        'bright_red': '\033[91m',
        'bright_green': '\033[92m',
        'bright_yellow': '\033[93m',
        'bright_blue': '\033[94m',
        'bright_magenta': '\033[95m',
        'bright_cyan': '\033[96m',
        'bright_white': '\033[97m',
        'reset': '\033[0m',
        'not_specified' : ''
    }
    
    backgrounds = {
        'black': '\033[40m',
        'red': '\033[41m',
        'green': '\033[42m',
        'yellow': '\033[43m',
        'blue': '\033[44m',
        'magenta': '\033[45m',
        'cyan': '\033[46m',
        'white': '\033[47m',
        'bright_black': '\033[100m',
        'bright_red': '\033[101m',
        'bright_green': '\033[102m',
        'bright_yellow': '\033[103m',
        'bright_blue': '\033[104m',
        'bright_magenta': '\033[105m',
        'bright_cyan': '\033[106m',
        'bright_white': '\033[107m',
        'not_specified' : ''
    }

    styles = {
        'reset': '\033[0m',
        'bold': '\033[1m',
        'dim': '\033[2m',
        'italic': '\033[3m',
        'underline': '\033[4m',
        'blink': '\033[5m',
        'inverse': '\033[7m',
        'hidden': '\033[8m',
        'strikethrough': '\033[9m',
        'not_specified' : ''
    }

    return colors[color] + styles[style] + backgrounds[background_color] + string + colors['reset']


def validate_url(url: str) -> bool:
    pattern = re.compile(
        r'^https://www\.youtube\.com/watch\?v=.+'
    )
    return bool(pattern.match(url))


def display_files(url):
    cmd = [
        'yt-dlp',
        '--cookies-from-browser', 'chrome:Profile 4',
        '-F',
        url
    ]
    return run_command(cmd)


def download_video(params):
    output = params['filenames']['input'] + '_video' + '.%(ext)s'
    url = params['url']
    extension = params['extension']
    if params['file_numbers']:
        file_specs = params['file_numbers'][0] + '/'
    else:
        file_specs = ''
    
    cmd = [
        'yt-dlp',
        '--no-playlist',
        '--cookies-from-browser', 'chrome:Profile 4',
        '-f', 
        f'{file_specs}bestvideo',
        '--output',
        output,
        '--merge-output-format',
        extension,
        url
    ]
    
    return run_command(cmd)


def download_audio(params):
    output = params['filenames']['input'] + '_audio' + '.%(ext)s'
    url = params['url']
    extension = params['extension']
    if params['file_numbers']:
        file_specs = params['file_numbers'][1] + '/'
    else:
        file_specs = ''
    
    cmd = [
        'yt-dlp',
        '--no-playlist',
        '--cookies-from-browser', 'chrome:Profile 4',
        '-f', 
        f'{file_specs}bestaudio',
        '--output',
        output,
        '--merge-output-format',
        extension,
        url
    ]
    
    return run_command(cmd)


def encode_audio(params):
    pcm_bit_depth = params['audio_bit_depth_dict'][params['audio_encode_bit_depth']][0]
    # filename = params['name'] + '_audio_only' + '.' + params['extension']
    # new_filename = params['name'] + '_audio_only' + '_' + params['audio_bit_depth_dict'][params['audio_encode_bit_depth']][1] + '.' +params['extension']
    input = find_file(params['filenames']['audio'])
    output = params['filenames']['audio_pcm'] + '.wav'
    
    cmd = [
        'ffmpeg', 
        '-i',
        input,
        '-c:v',
        'copy', 
        '-c:a', 
        pcm_bit_depth,
        output
    ]
    
    return run_command(cmd)


def merge(params):
    pcm_bit_depth = params['audio_bit_depth_dict'][params['audio_encode_bit_depth']][0]
    video_filename = find_file(params['filenames']['video'])
    audio_filename = find_file(params['filenames']['audio_pcm'])
    output = params['filenames']['output'] + '.mkv'

    cmd = [
        'ffmpeg', 
        '-i',
        video_filename,
        '-i',
        audio_filename,
        '-c:v',
        'copy', 
        '-c:a', 
        pcm_bit_depth,
        output
    ]
    
    return run_command(cmd)


def run_command(cmd):
    process = subprocess.Popen(cmd)
    process.communicate()
    return


def main():

    files = []

    while True: 
        url = input(print_color('URL:\n', params['color']))
        
        if validate_url(url):
            params['url'] = url
            break
    
    create_filenames(params)

    only_audio = input(print_color('Only audio? (Y/N):\n', params['color'])).upper()

    if (find_file(params['filenames']['video']) == False) or (find_file(params['filenames']['audio']) == False):
    
        display_files(params['url'])

        video_file_number = input(print_color('Choose video file number:\n', params['color']))
        audio_file_number = input(print_color('Choose audio file number:\n', params['color']))
        params['file_numbers'] = (video_file_number, audio_file_number)

        if find_file(params['filenames']['video']) == False and only_audio != 'Y':
            download_video(params)
            files.append(find_file(params['filenames']['video']))
        else:
            files.append(find_file(params['filenames']['video']))

        if find_file(params['filenames']['audio']) == False:
            download_audio(params)
            files.append(find_file(params['filenames']['audio']))
        else:
            files.append(find_file(params['filenames']['audio']))
    
    else:
        files.append(find_file(params['filenames']['video']))
        files.append(find_file(params['filenames']['audio']))

    
    if find_file(params['filenames']['audio_pcm']) == False:
        encode_audio(params)
        files.append(find_file(params['filenames']['audio_pcm']))    
    else:
        files.append(find_file(params['filenames']['audio_pcm']))

    
    if find_file(params['filenames']['output']) == False and only_audio != 'Y':
        merge(params)

    print(files)

    if only_audio != 'Y':
        for file in files:
            if os.path.exists(file):
                os.remove(file)

        return


main()