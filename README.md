# Automatic-EBS-Snapshot-and-Cleanup

## 📌 Objective

Automate EBS snapshot creation and delete snapshots older than 30 days using AWS Lambda and Boto3.

---

## 🛠️ Services Used

* AWS EC2 (EBS)
* AWS Lambda
* AWS IAM
* Amazon EventBridge
* CloudWatch Logs
* Boto3

---

## ⚙️ Steps Performed

### 1. EBS Setup

* Created / selected an EBS volume
* Noted the Volume ID

---

### 2. IAM Role

* Role Name: LambdaEbsSnapshotRole
* Policy: AmazonEC2FullAccess

---

### 3. Lambda Function

* Runtime: Python 3.14
* Function Name: EbsSnapshotAndCleanup

---

### 4. Boto3 Script Features

* Created snapshot for EBS volume
* Tagged snapshot (CreatedBy = Lambda)
* Deleted snapshots older than 30 days #(For testing pourpose use minutes)*

---

### 5. Testing

* Manually triggered Lambda
* Verified snapshots in EC2 console

## Post Script Triggered created snapsots for refrences.

 <img width="1488" height="211" alt="image" src="https://github.com/user-attachments/assets/06030ef9-e6f8-4814-b67c-b5aaa00d7b8d" />

* Old Snapshots get deleted and New Created
  
  <img width="1495" height="158" alt="image" src="https://github.com/user-attachments/assets/ed67e963-e417-49d0-a6b0-49c1e4a61bbb" />

  

---

### 6. Automation

* Configured EventBridge rule (weekly trigger)

---

## 📊 Output

* New snapshot created successfully
* Old snapshots (>30 days) deleted

---

## 📸 Screenshots

(Add screenshots here)

* EBS volume
* IAM role
* Lambda function
* EventBridge rule
* Snapshot list

---

## ✅ Conclusion

Successfully automated backup and cleanup of EBS snapshots using AWS Lambda.

---

