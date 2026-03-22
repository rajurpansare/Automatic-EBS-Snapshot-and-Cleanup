import boto3
import datetime

def lambda_handler(event, context):
    ec2 = boto3.client('ec2', region_name='ap-south-1')

    volume_id = 'vol-08f9b33b4cae2a728'

    print(f"Creating snapshot for volume: {volume_id}")

    # Create snapshot
    snapshot = ec2.create_snapshot(
        VolumeId=volume_id,
        Description='Automated snapshot by Lambda'
    )

    snapshot_id = snapshot['SnapshotId']
    print(f"✅ Created snapshot: {snapshot_id}")

    # Tag snapshot
    ec2.create_tags(
        Resources=[snapshot_id],
        Tags=[{'Key': 'CreatedBy', 'Value': 'Lambda'}]
    )

    # 🔹 Cleanup old snapshots
    #THIS WAS USED TO Create Test Enviornment
    #retention_minutes = 2
    #cutoff_time = datetime.datetime.utcnow() - datetime.timedelta(minutes=retention_minutes)
    retention_days = 30
    cutoff_time = datetime.datetime.utcnow() - datetime.timedelta(days=retention_days)  

    print(f"Deleting snapshots older than: {cutoff_time}")

    # Use paginator (IMPORTANT)
    paginator = ec2.get_paginator('describe_snapshots')

    for page in paginator.paginate(
        OwnerIds=['self'],
        Filters=[
            {'Name': 'tag:CreatedBy', 'Values': ['Lambda']},
            {'Name': 'volume-id', 'Values': [volume_id]}
        ]
    ):
        for snap in page['Snapshots']:
            snapshot_id = snap['SnapshotId']
            start_time = snap['StartTime'].replace(tzinfo=None)
            state = snap['State']

            print(f"Checking snapshot {snapshot_id} | Time: {start_time} | State: {state}")

            # Skip snapshots that are not completed
            if state != 'completed':
                print(f"Skipping {snapshot_id} (not completed)")
                continue

            # Delete if older than cutoff
            if start_time < cutoff_time:
                try:
                    ec2.delete_snapshot(SnapshotId=snapshot_id)
                    print(f"🗑️ Deleted snapshot: {snapshot_id}")
                except Exception as e:
                    print(f"Error deleting {snapshot_id}: {str(e)}")

    return {
        'statusCode': 200,
        'body': 'Snapshot creation and cleanup completed'
    }
