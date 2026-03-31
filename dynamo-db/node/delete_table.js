import { DynamoDBClient, DeleteTableCommand } from "@aws-sdk/client-dynamodb";

const REGION = "us-east-1"; 
const TABLE_NAME = "UsersTable";

// Create an Amazon DynamoDB service client object.
const client = new DynamoDBClient({ region: REGION });

const params = {
  TableName: TABLE_NAME,
};

const run = async () => {
  try {
    const data = await client.send(new DeleteTableCommand(params));
    console.log("Table Deletion Initiated:", data.TableDescription.TableName);
    return data;
  } catch (err) {
    if (err.name === "ResourceNotFoundException") {
      console.log("Error: Table not found.");
    } else {
      console.error("Error deleting table:", err);
    }
  }
};

run();
