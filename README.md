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
* Deleted snapshots older than 30 days

---

### 5. Testing

* Manually triggered Lambda
* Verified snapshots in EC2 console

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

