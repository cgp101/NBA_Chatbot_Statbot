import pandas as pd
def create_eost_text(row):
    """Create text for End of Season Teams file"""
    text = f"{row['player']}"
    # Add league, type of award , team number, and season
    if pd.notna(row.get('lg')):
        text += f" playing in the {row['lg']}"
    if pd.notna(row.get('type')):
        award_type = row['type']
        text += f" was selected to the {award_type}"
    if pd.notna(row.get('number_tm')):
        team_num = row['number_tm']
        text += f" {team_num} team"
    text += f" for the {row['season']} season"
    return text

def create_text_for_embedding(row, source_file):
    """Wrapper function to match main chunker interface"""
    return create_eost_text(row)

# Testing with sample data from End of Season Teams file 
if __name__ == "__main__":
    test_row = pd.Series({
        'season': 2024,
        'lg': 'NBA',
        'type': 'All-Defense',
        'number_tm': '1st',
        'player': 'Rudy Gobert',
        'player_id': 'goberru01',
        'position': 'C'
    })
    text = create_eost_text(test_row)
    print("Generated text:")
    print(text)