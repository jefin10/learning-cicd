# AWS DynamoDB Examples (Node.js & Go)

This project provides standalone examples for common DynamoDB operations: creating a table, updating an item, and deleting a table.

## Prerequisites
- [AWS CLI](https://aws.amazon.com/cli/) configured with credentials.
- [Node.js](https://nodejs.org/) (for Node.js examples).
- [Go](https://go.dev/) (for Go examples).

## Node.js Implementation
Located in the `node/` directory.

### Setup
```bash
cd node
npm install
```

### Running the Scripts
- **Create Table**: `node create_table.js`
- **Update Item**: `node update_item.js`
- **Delete Table**: `node delete_table.js`

## Go Implementation
Located in the `go/` directory.

### Running the Scripts
- **Create Table**: `go run create_table.go`
- **Update Item**: `go run update_item.go`
- **Delete Table**: `go run delete_table.go`

## Testing with DynamoDB Local (Optional)
If you'd like to test these without real AWS charges, you can use DynamoDB Local. Update the endpoint in the client configuration to `http://localhost:8000`.

```javascript
// Node.js
const client = new DynamoDBClient({
  region: "us-east-1",
  endpoint: "http://localhost:8000"
});
```

```go
// Go
cfg, err := config.LoadDefaultConfig(context.TODO(),
    config.WithRegion("us-east-1"),
    config.WithEndpointResolverWithOptions(aws.EndpointResolverWithOptionsFunc(
        func(service, region string, options ...interface{}) (aws.Endpoint, error) {
            return aws.Endpoint{URL: "http://localhost:8000"}, nil
        },
    )),
)
```
