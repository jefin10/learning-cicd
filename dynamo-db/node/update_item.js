import { DynamoDBClient } from "@aws-sdk/client-dynamodb";
import { DynamoDBDocumentClient, UpdateCommand } from "@aws-sdk/lib-dynamodb";

const REGION = "us-east-1";
const TABLE_NAME = "UsersTable";

// Create an Amazon DynamoDB service client object.
const client = new DynamoDBClient({ region: REGION });
const docClient = DynamoDBDocumentClient.from(client);

const params = {
  TableName: TABLE_NAME,
  Key: {
    UserId: "user_123", // The primary key of the item to update
  },
  // UpdateExpression defines the attributes to be updated, the new values, and any aliases.
  UpdateExpression: "set Age = :age, City = :city",
  ExpressionAttributeValues: {
    ":age": 30,
    ":city": "New York",
  },
  ReturnValues: "ALL_NEW", // Returns the item after it was updated
};

const run = async () => {
  try {
    const data = await docClient.send(new UpdateCommand(params));
    console.log("Item Updated Successfully:", data.Attributes);
    return data;
  } catch (err) {
    if (err.name === "ResourceNotFoundException") {
      console.error("Error: Table not found. Please create the table first.");
    } else {
      console.error("Error updating item:", err);
    }
  }
};

run();
