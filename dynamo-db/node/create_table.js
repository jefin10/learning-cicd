import { DynamoDBClient, CreateTableCommand } from "@aws-sdk/client-dynamodb";

const REGION = "us-east-1"; 
const TABLE_NAME = "UsersTable";

// Create an Amazon DynamoDB service client object.
const client = new DynamoDBClient({ region: REGION });

const params = {
  TableName: TABLE_NAME,
  AttributeDefinitions: [
    {
      AttributeName: "UserId", // Name of the attribute
      AttributeType: "S",     // Type: String
    },
  ],
  KeySchema: [
    {
      AttributeName: "UserId", // Name of the key
      KeyType: "HASH",        // Key type: Partition Key
    },
  ],
  ProvisionedThroughput: {
    ReadCapacityUnits: 5,
    WriteCapacityUnits: 5,
  },
};

const run = async () => {
  try {
    const data = await client.send(new CreateTableCommand(params));
    console.log("Table Created Successfully:", data.TableDescription.TableName);
    return data;
  } catch (err) {
    if (err.name === "ResourceInUseException") {
      console.log("Error: Table already exists.");
    } else {
      console.error("Error creating table:", err);
    }
  }
};

run();
