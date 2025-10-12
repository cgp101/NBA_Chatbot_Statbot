import pandas as pd

def create_text_for_embedding(row, source_file):
    """Create text for embedding generation"""
    
    # Handle different file types
    if "Player" in source_file and "Award" not in source_file:
        return create_player_text(row)
    elif "Award" in source_file or "All-Star" in source_file:
        return create_award_text(row)
    elif "Team" in source_file:
        return create_team_text(row)
    else:
        return str(row.to_dict())

def create_player_text(row):
    """Create text for player stats"""
    text = f"{row['player']} played for {row['team']} in the {row['season']} season"
    
    if pd.notna(row.get('g')):
        text += f", appearing in {int(row['g'])} games"
    
    # Basic stats
    stats = []
    if pd.notna(row.get('pts_per_game')):
        stats.append(f"{row['pts_per_game']:.1f} points")
    if pd.notna(row.get('trb_per_game')):
        stats.append(f"{row['trb_per_game']:.1f} rebounds")
    if pd.notna(row.get('ast_per_game')):
        stats.append(f"{row['ast_per_game']:.1f} assists")
    
    if stats:
        text += f", averaging {', '.join(stats)} per game"
    
    # Shooting
    if pd.notna(row.get('fg_percent')):
        text += f". Shot {row['fg_percent']:.1%} from the field"
    if pd.notna(row.get('x3p_per_game')) and row['x3p_per_game'] > 0:
        text += f", {row['x3p_per_game']:.1f} threes per game"
    
    # Advanced stats
    if pd.notna(row.get('per')):
        text += f". PER: {row['per']:.1f}"
    if pd.notna(row.get('ws')):
        text += f", Win Shares: {row['ws']:.1f}"
    if pd.notna(row.get('bpm')):
        text += f", BPM: {row['bpm']:.1f}"
    
    return text

def create_team_text(row):
    """Create text for team stats"""
    text = f"The {row['team']} in the {row['season']} season"
    
    if pd.notna(row.get('wins')) and pd.notna(row.get('losses')):
        text += f" finished {int(row['wins'])}-{int(row['losses'])}"
    
    if pd.notna(row.get('pts_per_game')):
        text += f", averaging {row['pts_per_game']:.1f} points per game"
    
    if pd.notna(row.get('opp_pts_per_game')):
        text += f" and allowing {row['opp_pts_per_game']:.1f} points"
    
    return text

def create_award_text(row):
    """Create text for awards/all-stars"""
    text = f"{row['player']}"
    
    if pd.notna(row.get('team')):
        text += f" of the {row['team']}"
    
    if 'award' in row.index and pd.notna(row['award']):
        text += f" won {row['award']}"
    elif 'All-Star' in str(row.get('selection', '')):
        text += f" was selected to the All-Star game"
    
    text += f" in {row['season']}"
    
    return text