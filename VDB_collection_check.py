from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv

load_dotenv()

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Get collection info
collection_info = client.get_collection("nba_stats")
total_count = collection_info.points_count

print(f"\nTotal documents in Qdrant: {total_count}\n")

# Scroll through ALL records and count by source file
source_file_counts = {}
offset = None

print("Counting documents by source file...")

while True:
    results = client.scroll(
        collection_name="nba_stats",
        limit=100,
        offset=offset,
        with_payload=True
    )
    
    points, next_offset = results
    
    if not points:
        break
    
    for point in points:
        source = point.payload.get('source_file', 'Unknown')
        source_file_counts[source] = source_file_counts.get(source, 0) + 1
    
    offset = next_offset
    if offset is None:
        break

# Display results
print("\nDocuments by source file:\n")
for source, count in sorted(source_file_counts.items()):
    print(f"  {source}: {count} documents")

# Check specifically for Player Per Game
if "Draft Pick History.csv" in source_file_counts:
    print(f"\n✓ Draft Pick History.csv IS uploaded ({source_file_counts['Draft Pick History.csv']} documents)")
else:
    print("\n✗ Draft Pick History.csv NOT found")

print()